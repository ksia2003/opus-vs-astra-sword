"""Capture extra scenarios exercised by the new test inside the offline sandbox."""
import contextlib,io,json
import host,replay,toolkit as tools

case=json.load(open('case.json'))
original=replay.run
seen=[]
size=0

def record(case,code=None):
    global size
    c=dict(case,code=code or case['code'])
    data=json.dumps(c)
    if c not in seen and size+len(data)<2000000 and len(seen)<64:
        seen.append(json.loads(data))
        size+=len(data)
    return original(case,code)

replay.run=record
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(open('regression.py').read(),'regression.py','exec'))
print(json.dumps(seen))
