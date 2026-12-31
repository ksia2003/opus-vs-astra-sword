"""Stray words behind the code never enter the conversation (12-30, clean2: they fed on themselves until the server refused it)."""
import json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import astra

USE=dict(input=1,read=0,output=1,w1=0,w5=0,usd=0)
CODE='I go north.\n```python\nstick(0,1,40)\n```'
class Tidy(unittest.TestCase):
    def test_words(self):
        for tail in ('',' end?'," endoftext strip fine.\x01? no. Let's go.\u2063?",'css\nContext check? \n```'):
            self.assertEqual(astra.tidy(CODE+tail),CODE)
        for whole in ('A note without code. ``` is fine.','```python\ncut off'):self.assertEqual(astra.tidy(whole),whole)
    def test_history_sent_and_saved(self):
        with tempfile.TemporaryDirectory() as d:
            sent=[]
            def invoke(p,seconds):
                sent.append(json.loads(json.dumps(p)))
                return CODE+' end of text dmv\x01?',USE
            with patch.object(astra,'invoke',invoke):
                me=astra.Player(d,'rules','high')
                self.assertEqual(me.ask('one')[0],CODE+' end of text dmv\x01?')  # the log keeps what was said
                me.ask('two')
                again=astra.Player(d,'rules','high')
                again.ask('three')
            for p in sent[1:]:
                self.assertEqual({m['content'][0]['text'] for m in p['input'] if m['role']=='assistant'},{CODE})
            self.assertNotIn('dmv',(Path(d)/'session.json').read_text())
    def test_a_conversation_from_before_is_cleaned_when_opened(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/'session.json').write_text(json.dumps(dict(model=astra.ASTRA,id='x',started=True,
                history=[astra.message('developer','r'),astra.message('user','a'),astra.message('assistant',CODE+' end?')])))
            with patch.object(astra,'invoke',return_value=(CODE,USE)) as invoke:astra.Player(d,'r','high').ask('b')
            self.assertEqual(invoke.call_args.args[0]['input'][2]['content'][0]['text'],CODE)
    def test_a_conversation_that_stays_refused_is_cut_and_then_left(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/'note.md').write_text('Badge one is next.')
            h=[astra.message('developer','r')]
            for i in range(20):h+=[astra.message('user',f'u{i}'),astra.message('assistant',CODE)]
            (Path(d)/'session.json').write_text(json.dumps(dict(model=astra.ASTRA,id='x',started=True,context=9,history=h)))
            sizes=[]
            def refuse(p,s):
                sizes.append(len(p['input']))
                e=astra.RejectedAnswer('stream error');e.kind=kind
                raise e
            def again():
                with patch.object(astra,'invoke',refuse),self.assertRaises(astra.RejectedAnswer):astra.Player(d,'r','high').ask('b')
            kind='server'  # an overloaded server is no reason to forget anything
            for _ in range(6):again()
            self.assertEqual(set(sizes),{42})
            kind='permanent';sizes.clear()
            for _ in range(4):again()
            self.assertEqual(sizes,[42,42,15,15])
            me=astra.Player(d,'r','high')
            self.assertFalse(me.started)  # player.py gives the note to a new conversation
            sent=[]
            with patch.object(astra,'invoke',lambda p,s:(sent.append(p),(CODE,USE))[1]):me.ask('b')
            self.assertEqual(len(sent[0]['input']),2)
    def test_one_answer_ends_the_count(self):
        with tempfile.TemporaryDirectory() as d:
            me=astra.Player(d,'r','high');me.open();me.refused=1
            with patch.object(astra,'invoke',return_value=(CODE,USE)):me.ask('b')
            self.assertEqual(astra.Player(d,'r','high').refused,0)
    def test_a_refusal_is_written_down(self):
        with tempfile.TemporaryDirectory() as d,patch.object(astra,'__file__',d+'/astra/__init__.py'),patch.dict('os.environ',SWORD_SAVE='x'):
            (Path(d)/'runs').mkdir()
            p=dict(prompt_cache_key='k',reasoning=dict(effort='high'),input=[1,2])
            astra.keep(p,dict(failure='stream error',said=dict(message='Request blocked.')),4.9)
            row=json.loads((Path(d)/'runs/astra-refused/log.jsonl').read_text())
            self.assertEqual((row['said'],row['items']),(dict(message='Request blocked.'),2))

if __name__=='__main__':unittest.main()
