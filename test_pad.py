import struct,unittest
from types import SimpleNamespace
from unittest.mock import patch
import bridge,device,extensions,host,screen
from test_link import Fake
import test_rules

SW=SimpleNamespace(AT=dict(buttons=8,stick=16),BTN={n:1<<i for i,n in enumerate(device.BUTTONS)})

@patch.dict('sys.modules',sw=SW)
class Pad(unittest.TestCase):
    def setUp(self):
        self.s=Fake()
        self.writes=[]
        write=self.s.wr
        self.s.wr=lambda a,d:(self.writes.append((a-self.s.base,bytes(d))),write(a,d))[1]
        self.game=host.Game(self.s)
    def sticks(self):return [struct.unpack('<4i',d) for a,d in self.writes if a==16]
    def keys(self):return [struct.unpack('<Q',d)[0] for a,d in self.writes if a==8]
    def test_held_across_steps_with_one_record(self):
        out=self.game.execute('pad([[20,[0,1]],[3,[0,1],"B"],[10,[0,1],"B+X",[1,0]]])')
        self.assertNotIn('error',out)
        self.assertEqual(self.sticks(),[(0,32767,0,0),(0,32767,0,0),(0,32767,32767,0),(0,0,0,0)])
        self.assertEqual(self.keys(),[0,2,6,0])
        self.assertEqual(len(out['inputs']),1)
        self.assertEqual(out['inputs'][0][1],33)
        self.assertEqual([b[0] for b in out['buttons']],['pad'])
    def test_text_releases_everything(self):
        seen=self.game.raw
        self.game.raw=lambda:dict(seen(),text=[['Hey!',960,900]] if len(self.writes)>1 else [])
        self.game.send('pad',[[[100,[1,0],'LSTICK'],[100,[1,0],'A']]],200)
        self.assertEqual(self.keys(),[16,0])
        self.assertEqual(self.sticks()[-1],(0,0,0,0))
        self.assertLess(self.game.inputs[-1][1],10)
    def test_cursor_before_the_start_presses_nothing(self):
        seen=self.game.raw
        self.game.raw=lambda:dict(seen(),cursor=['P_cursor_00',1,1])
        self.game.send('pad',[[[10,[1,0],'A']]],10)
        self.assertFalse(self.writes)
    def test_lost_game_releases(self):
        step=self.s.frames
        self.s.frames=lambda n,tmax:None if len(self.writes)>1 else step(n,tmax)
        self.assertIn('error',self.game.execute('pad([[40,[1,0],"B"]])'))
        self.assertEqual(self.writes[-2:],[(16,bytes(16)),(8,bytes(8))])
    def test_a_long_hold_outlasts_the_inactivity_cutoff(self):
        self.game.progress.at-=100
        self.game.send('pad',[[[40,[0,1]]]],40)
        self.assertEqual(self.game.inputs[-1][1],40)
    def test_bad_steps_press_nothing(self):
        for steps in ([],[[301,[0,0]]],[[200,[0,0]],[101,[0,0]]],[[5,[2,0]]],[[5,[0,0],'HOME']],[[5]],[[0,[0,0]]],
                      [[3,[0,0],'A'],[3,[0,0]],[3,[0,0],'ZL']],[[5,[0,0],None,[0]]]):
            with self.assertRaises(ValueError,msg=steps):self.game.send('pad',[steps],1)
        self.assertFalse(self.writes)
        self.assertEqual(len(device.pad_steps([[3,[0,0],'A'],[9,[0,0]],[3,[0,0],'ZL']])),3)
        self.assertEqual(len(device.pad_steps([[60,[0,0],'A'],[60,[0,1],'A']])),2)
    def test_offered_to_tools(self):
        self.assertIn('pad',extensions.ACTIONS)
        self.assertEqual(screen.words('pad',[[[1,[0,0]]]])[0],'nav')

class Confirm(test_rules.Base):
    """ZL confirms like A. The run's rules are asked for both."""
    def used_up(self):
        self.k.book.armed=True
        self.say('You encountered a very strong-looking Onix!')
        self.say('You encountered a wild Scraggy!')
        ball=test_rules.BALLS
        self.k.look(dict(ball,frame=self.f))
        g=bridge.Endpoint(test_rules.Shown(dict(state=dict(ball,frame=self.f))))
        g.rules=self.k
        sent=[]
        g.d.send=lambda *a:(sent.append(a),g.d.inputs.append(a))
        g.view()
        return g,sent
    def test_zl_is_refused_and_sends_nothing(self):
        g,sent=self.used_up()
        for args in (('press',['ZL'],3),('press',['zl'],3),('press',['A'],3),
                     ('pad',[[[3,[0,0],'B+ZL']]],3),('pad',[[[20,[0,1]],[3,[0,1],'A']]],23)):
            with self.assertRaises(device.Forbidden,msg=args) as why:g.call('send',args)
            self.assertIn('Route 5',str(why.exception))
        self.assertFalse(sent)

if __name__=='__main__':unittest.main()
