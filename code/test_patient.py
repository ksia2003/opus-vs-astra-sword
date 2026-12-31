"""A request that is never answered (late1 b turn 686, 12-29: 7 m 45 s) is asked again after 100 s, and the record counts a minute of it."""
import json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import player,race
from workshop import put

class Patient(unittest.TestCase):
    def test_asks_again_and_gives_longer_each_time(self):
        asked=[]
        def ask(text,pictures,seconds):
            asked.append(seconds)
            if len(asked)<3:raise TimeoutError('no answer in time')
            return 'reply',dict(seconds=5)
        late=[]
        self.assertEqual(player.patient(ask,'x',[],lambda:late.append(1))[0],'reply')
        self.assertEqual((asked,len(late)),([100,200,None],2))
    def test_the_last_try_and_other_errors_go_on_as_before(self):
        def never(*a):raise TimeoutError('no answer in time')
        with self.assertRaises(TimeoutError):player.patient(never,'x',[])
        calls=[]
        def broken(*a):
            calls.append(1)
            raise RuntimeError('usage limit')
        with self.assertRaises(RuntimeError):player.patient(broken,'x',[])
        self.assertEqual(len(calls),1)
    def test_the_record_counts_one_minute_of_a_lost_answer(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/'runs/x'
            for k in 'ab':(root/k).mkdir(parents=True)
            with patch('race.advance') as advance:
                lane=dict(frames=0,real=1000.0,end='',base=500,excluded_until=-1)
                put(root/'race.json',dict(news=[],players=dict(a='opus',b='astra'),names=dict(a='A',b='B'),minutes=60,lanes=dict(a=dict(lane,lost=0,badges=[],splits={}),b=dict(lane,lost=0,badges=[],splits={}))))
                # A hundred seconds have passed since the question at 400 on the lane's own clock.
                put(root/'clock.json',dict(clock=500,played=dict(a=500,b=500)))
                race.failed_call(root/'a',400)
                self.assertEqual(json.loads((root/'race.json').read_text())['lanes']['a']['real'],960)
                self.assertTrue(advance.called)

if __name__=='__main__':unittest.main()
