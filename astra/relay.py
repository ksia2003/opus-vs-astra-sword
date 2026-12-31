"""One CLI request per turn. The game conversation never goes to the refresh process."""
from contextlib import contextmanager
from http.client import HTTPSConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import re
from secrets import token_urlsafe
from threading import Thread, Lock
from . import checked_stream, RelayRejected
from .login import login


class TokenExpired(RelayRejected):
    pass


def fetch(payload, audit):
    token, account = login()
    try:
        return request(payload, audit, token, account)
    except TokenExpired:
        token, account = login(rejected=token)
        return request(payload, audit, token, account)


def request(payload, audit, token, account):
    key = payload['prompt_cache_key']
    headers = {'Authorization':'Bearer '+token, 'ChatGPT-Account-ID':account,
               'Content-Type':'application/json', 'Accept':'text/event-stream',
               'originator':'codex_cli_rs', 'User-Agent':'codex_cli_rs/0.177.1',
               'session-id':key, 'thread-id':key}
    conn = HTTPSConnection('chatgpt.com', timeout=480)
    try:
        conn.request('POST','/backend-api/codex/responses',json.dumps(payload).encode(),headers)
        import os
        if os.getenv('SWORD_EDGE_LOG'):
            import edge_clock
            edge_clock.sent()
        stream = conn.getresponse()
        if stream.status != 200:
            reason = f'HTTP {stream.status}'
            try:
                err = json.loads(stream.read(16384)).get('error', {})
                code = err.get('code') or err.get('type') or ''
                if stream.status == 401 and code == 'token_expired':
                    raise TokenExpired('HTTP 401 token_expired')
                if re.fullmatch('[a-z_]{1,80}',code):
                    reason += ' '+code
            except TokenExpired:
                raise
            except (ValueError, AttributeError, TypeError):
                pass
            raise RelayRejected(reason)
        return checked_stream(stream,audit)
    finally:
        conn.close()


@contextmanager
def endpoint(payload, audit):
    route = '/'+token_urlsafe(24)
    lock = Lock()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args):
            pass

        def do_POST(self):
            if self.path != route+'/responses' or not lock.acquire(False):
                return self.send_error(403)
            try:
                self.rfile.read(int(self.headers['Content-Length']))
                # Discard all CLI instructions, files, environment and tools.
                body = fetch(payload,audit)
            except RelayRejected as exc:
                kind = audit.get('error_kind')
                if kind=='server' and str(exc)=='stream error':kind=None
                audit['failure'] = {'auth':'401 authentication','limit':'usage limit',
                                    'rate':'429 rate limit','server':'network error'}.get(kind,str(exc))
                return self.send_error(400)
            except Exception as exc:
                audit['failure'] = 'network error '+type(exc).__name__
                return self.send_error(400)
            self.send_response(200)
            self.send_header('Content-Type','text/event-stream')
            self.end_headers()
            self.wfile.write(body)

    with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
        thread = Thread(target=server.serve_forever,args=(.02,),daemon=True)
        thread.start()
        try:
            yield f'http://127.0.0.1:{server.server_port}{route}'
        finally:
            server.shutdown()
            thread.join()
