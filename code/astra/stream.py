"""Validate a complete, text-only response before handing any bytes to Codex."""
import json
import re
import sys
from . import ASTRA, RelayRejected, classify_error, status_kind

KNOWN = {
    'response.created','response.in_progress','response.completed',
    'response.output_item.added','response.output_item.done',
    'response.content_part.added','response.content_part.done',
    'response.output_text.delta','response.output_text.done',
    'response.reasoning_text.delta','response.reasoning_text.done',
    'response.reasoning_summary_part.added','response.reasoning_summary_part.done',
    'response.reasoning_summary_text.delta','response.reasoning_summary_text.done',
    'codex.rate_limits','response.metadata',
}
CALL = re.compile(r'(?:^|[._-])(?:tools?|calls?|arguments|functions?|mcp|shell|web_search|file_search|computer_use)(?:[._-]|$)',re.I)
FIELDS = {'item','items','output','text','delta','content','part','message','messages','refusal','input','command','output_text','input_text','tool_calls','function_call','tool_call','output_item'}

def carries_payload(value):
    if isinstance(value,list):
        return any(carries_payload(v) for v in value)
    if isinstance(value,dict):
        return any(k.lower() in FIELDS or CALL.search(k) or
                   (k=='type' and isinstance(v,str) and CALL.search(v)) or carries_payload(v)
                   for k,v in value.items())
    return False

def message_text(item):
    if item.get('type')!='message' or item.get('role','assistant')!='assistant':return ''
    if item.get('status','completed')!='completed':return ''
    return ''.join(p['text'] for p in item.get('content',[])
                   if p.get('type')=='output_text' and isinstance(p.get('text'),str))

def label(*values):
    """Short protocol names only, never the server's prose or the model's text."""
    return ' '.join(str(v) for v in values if re.fullmatch(r'[a-zA-Z0-9_.:-]{1,100}',str(v)) and v is not None)

def checked_stream(stream,audit):
    try:return collect(stream,audit)
    except RelayRejected:raise
    except (ValueError,TypeError,AttributeError,KeyError,RecursionError) as exc:
        raise RelayRejected('malformed stream') from exc

def collect(stream,audit):
    data=bytearray()
    messages=[]
    completed=None
    for line in stream:
        if not line.startswith(b'data:'):continue
        body=line[5:].strip()
        if body==b'[DONE]':break
        event=json.loads(body)
        kind=event['type']
        response=event.get('response',{})
        if kind in ('response.failed','error','response.incomplete'):
            source=response if kind!='error' else event
            status=event.get('status',source.get('status'))
            error=source.get('error') or source
            classify_error(error,audit,status_kind(status))
            detail=(response.get('incomplete_details') or {}).get('reason')
            if isinstance(error,dict):audit['detail']=label(kind,status,error.get('code'),error.get('type') if error.get('type')!=kind else None,detail)
            # For our own log only (astra.keep): never the player's or the page's.
            if isinstance(error,dict):audit['said']={k:str(error[k])[:400] for k in ('code','type','message','param') if error.get(k)}
            raise RelayRejected('stream error')
        if kind not in KNOWN:
            name=kind if re.fullmatch(r'[a-zA-Z][a-zA-Z0-9_.:-]{0,99}',kind) else '<invalid>'
            blocked=carries_payload(event)
            print('astra stream', 'blocked' if blocked else 'dropped',name,file=sys.stderr,flush=True)
            if blocked:
                audit['detail']=name
                raise RelayRejected('blocked event')
            audit.setdefault('dropped',[]).append(name)
            continue
        if completed is not None:
            if kind in ('codex.rate_limits','response.metadata'):continue
            raise RelayRejected('malformed stream')
        if any(k in event for k in ('call_id','tool_calls','function_call','tool_call','arguments')):
            audit['detail']=label(kind)
            raise RelayRejected('blocked tool')
        items=([event['item']] if 'item' in event else [])+response.get('output',[])
        for item in items:
            if item['type'] not in ('message','reasoning'):
                audit['detail']=label(kind,item['type'])
                raise RelayRejected('blocked tool')
            if any(CALL.search(part.get('type','')) for part in item.get('content') or []):
                raise RelayRejected('blocked tool')
        if kind=='response.output_item.done':
            messages.append(message_text(event['item']))
        if kind=='response.completed':
            if response.get('model')!=ASTRA:raise RelayRejected('model mismatch')
            if response.get('status','completed')!='completed':raise RelayRejected('incomplete')
            completed=response
        data.extend(b'event: '+kind.encode()+b'\n' + b'data: '+body+b'\n\n')
    if completed is None:raise RelayRejected('incomplete')
    final=[message_text(item) for item in completed.get('output',[])]
    text='\n'.join(filter(None,final if any(final) else messages)).strip()
    if not text:raise RelayRejected('empty answer')
    use=completed['usage']
    audit.update(completed=True,returned_model=ASTRA,answer=text,turn_usage=dict(
        input_tokens=use['input_tokens'],output_tokens=use['output_tokens'],
        cached_input_tokens=(use.get('input_tokens_details') or {}).get('cached_tokens'),
        reasoning_output_tokens=(use.get('output_tokens_details') or {}).get('reasoning_tokens')))
    return bytes(data)
