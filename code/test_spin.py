import struct,unittest
from types import SimpleNamespace
from unittest.mock import patch
import device,host,screen
from test_link import Fake

@patch.dict('sys.modules',sw=SimpleNamespace(AT=dict(buttons=8,stick=16),BTN={'A':1}))
class Spin(unittest.TestCase):
    def setUp(self):
        self.s=Fake()
        self.game=host.Game(self.s)
    def turns(self):return [struct.unpack('<ii',w) for w in self.s.writes[:-1]]
    def test_never_neutral_between_directions(self):
        out=self.game.execute('spin("right",16)')
        self.assertNotIn('error',out)
        self.assertEqual(len(self.turns()),16)
        self.assertNotIn(bytes(8),self.s.writes[:-1])
        self.assertEqual(self.s.writes[-1],bytes(8))
        self.assertEqual(self.turns()[0],(0,32767))
        self.assertEqual(self.turns()[2],(32767,0))   # clockwise: up, then right
        self.assertEqual(out['buttons'],[['spin',1,16]])
        self.assertEqual(len(out['inputs']),1)
    def test_left_is_the_other_way(self):
        self.game.execute('spin("left",8)')
        self.assertEqual(self.turns()[2],(-32767,0))
    def test_text_ends_it(self):
        seen=self.game.raw
        self.game.raw=lambda:dict(seen(),text=[['Hey!',960,900]] if len(self.s.writes)>5 else [])
        self.game.send('spin',[1],100)
        self.assertLess(self.game.inputs[-1][1],10)
        self.assertEqual(self.s.writes[-1],bytes(8))
    def test_bad_arguments_press_nothing(self):
        for code in ('spin("up",9)','spin(1,9)'):
            self.assertIn('error',self.game.execute(code))
        for args in (([2],9),([1],0),([1],181),([True],9),([1],1.5)):
            with self.assertRaises(ValueError):self.game.send('spin',*args)
        self.assertFalse(self.s.writes)
    def test_lost_game_releases(self):
        step=self.s.frames
        self.s.frames=lambda n,tmax:None if len(self.s.writes)>3 else step(n,tmax)
        self.assertIn('error',self.game.execute('spin("right",40)'))
        self.assertEqual(self.s.writes[-1],bytes(8))
    def test_shown_in_plain_words(self):
        self.assertEqual(screen.words('spin',['right',40]),('nav','Spin right',''))

if __name__=='__main__':unittest.main()
