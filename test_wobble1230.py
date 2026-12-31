"""A pointer that only bobs on the spot is not another screen. Pairs as the device refused them (late1, finishtry1: 25 turns)."""
import json,unittest
from pathlib import Path
import bridge,host,safety

PAIRS={p['turn']:(p['before'],p['after']) for p in json.loads(Path(__file__).with_name('wobble1230.json').read_text())}

class Wobble(unittest.TestCase):
    def test_recorded(self):
        # A page that opened, a Box cell's menu, a list that lost its pointer: those did change.
        changed={'late1/a261','late1/a341','late1/a747','late1/a756','late1/b89'}
        for name,(a,b) in PAIRS.items():
            self.assertEqual(bridge.unchanged(a,b),name not in changed,name)
            self.assertEqual(bridge.unchanged(b,a),name not in changed,name)
    def test_another_cell_or_other_words_are_a_change(self):
        a,b=PAIRS['late1/a741']
        for cursor in ([b['cursor'][0],767,b['cursor'][2]+139],[b['cursor'][0],767+97,b['cursor'][2]],[a['cursor'][0],767,a['cursor'][2]+14],None):
            self.assertFalse(bridge.unchanged(a,dict(b,cursor=cursor)),cursor)
        self.assertFalse(bridge.unchanged(a,dict(b,text=b['text']+[['Yes',1713,729]])))
        a,b=PAIRS['late1/a136']
        self.assertFalse(bridge.unchanged(a,dict(b,text=b['text']+[['Yes',1713,729]])))
        self.assertFalse(bridge.unchanged(a,dict(b,text=[['Do you want to teach it?',*r[1:]] if r[0]=='You booted up the TM.' else r for r in b['text']])))
    def test_two_looks_of_the_script_side(self):
        a,b=PAIRS['late1/a741']
        self.assertTrue(host.same_view(a,b))
        self.assertFalse(host.same_view(a,dict(b,cursor=[b['cursor'][0],767,b['cursor'][2]+139])))

    def test_plain_arrow_on_a_list_and_on_a_target(self):
        """clean3: "Selection moved" on the Pokémon Center's shop list and on a target of a double battle, both on the spot."""
        from unittest.mock import patch
        import replay,sys
        from test_link import Fake
        self.enterContext(patch.dict(sys.modules,sw=replay.sw))
        for at,text in (([968,343],[['Potion',1238,342],['Super Potion',1238,428]]),([575,368],[['Klink',560,420]]),([1400,982],[['Ready to Battle!',1500,980]])):
            for dx,dy,ok in ((0,0,True),(0,-5,True),(20,6,True),(0,50,False),(0,-86,False),(60,0,False)):
                a=dict(frame=1,pos=[1,2,3],text=text,cursor=['P_cursor_00',*at])
                b=dict(a,frame=2,cursor=['P_cursor_00',at[0]+dx,at[1]+dy])
                self.assertEqual(bridge.unchanged(a,b),ok,(at,dx,dy))
                e=bridge.Endpoint(Fake());e.fast=['bag'];e.last=a;sent=[]
                e.d.send=lambda *x:(sent.append(x),e.d.inputs.append([x[0],x[1],0,3]))
                def view():e.last=b
                e.view=view
                e.recheck=lambda old:None
                if ok:e.call('send',['press',['A'],3])
                else:
                    with self.assertRaises(safety.Stale):e.call('send',['press',['A'],3])
                self.assertEqual(len(sent),int(ok))

if __name__=='__main__':unittest.main()
