"""rehearse.py on|off : a run from a new game, switched on in the same order as the public broadcast (START.md), but private.
YouTube private, Twitch with its bandwidth test, OBS records and the files go to the Drive as in the real one (record.rehearsal).
  duo.py sync; duo.py new NAME --player-a opus --player-b astra; rehearse.py on     (after `on` nothing here watches or stops the run)
  rehearse.py off [--now]                                                                   saves, closes, ends the broadcast, gives OBS its profile back"""
import sys,time
import daily,duo,duo_air,live,obs,onair,testprofile

def on():
    duo.idle()
    folder=duo.CURRENT.resolve()
    if (folder/'broadcast.allow').exists() or (folder/'resume.json').exists():raise SystemExit('use a separate private run')
    (folder/'scene.before').write_text(live.scene())
    testprofile.make()
    (folder/'rehearsal').touch()
    duo.on('private','Gen8 Duo rehearsal')
    # Once more after a minute on air: still private, and Twitch still only measured.
    while time.time()-daily.load(folder/'air.json')['sent_at']<60:time.sleep(2)
    try:duo_air.audit(folder,'minute')
    except (Exception,SystemExit):
        (folder/'unsafe').touch()
        raise
    (folder/'minute.ok').touch()
    print('private, on air')

def off(now=False):
    folder=duo.CURRENT.resolve()
    if not (folder/'rehearsal').is_file():raise SystemExit('not a rehearsal')
    duo.off(now)
    # The recorder stops OBS by itself once the broadcast has ended. The profile may only change after that.
    until=time.monotonic()+120
    while any(o['outputActive'] for o in onair.ask('GetOutputList')['outputs']) or not daily.load(folder/'rec.json').get('done'):
        if time.monotonic()>until:raise SystemExit('OBS still sends or records, keeping the test profile')
        time.sleep(2)
    testprofile.remove()
    live.scene((folder/'scene.before').read_text())
    print('off, profile back')

if __name__=='__main__':
    obs.use_duo()
    dict(on=on,off=lambda:off('--now' in sys.argv))[sys.argv[1]]()
