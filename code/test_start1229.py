"""The new game's photo line-up and Yes/No check had no cursor (12-29 trial start1: pick("Yes") answered inspect, A was refused).
The panes were read from the running game (fix1229c). No game, no model."""
import base64,ctypes,json,unittest,zlib
from unittest.mock import patch
with patch.object(ctypes,'WinDLL',create=True):
    import sw
import host,safety

MEASURED=json.loads(zlib.decompress(base64.b64decode(
    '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'
)))

def marked(panes):
    c=sw.Sword.chosen(None,panes)
    return c and c['name']

def state(panes,frame=1):
    return host.describe(panes,sw.Sword.chosen(None,panes),(0,0,0),frame)

class Screen(host.Game):
    """The confirmation check as a device: LEFT and RIGHT move between the two recorded screens."""
    protect=True
    def __init__(self,at):
        super().__init__(self)
        self.at,self.now,self.pressed=at,0,[]
    def frame(self):return self.now
    def keyboard(self):return 0
    def sense(self):
        panes=MEASURED[self.at] if self.at in MEASURED else []
        return panes,sw.Sword.chosen(None,panes) if panes else None,(0,0,0),self.now
    def frames(self,n):self.now+=n
    def send(self,name,args,hold):
        self.pressed.append(args[0])
        self.at={'LEFT':'yes','RIGHT':'no','A':'done:'+self.at}[args[0]]
        self.now+=hold

class Confirm(unittest.TestCase):
    def test_cursor_is_reported_by_its_word(self):
        self.assertEqual(state(MEASURED['yes'])['cursor'],['Yes',1124,528])
        self.assertEqual(state(MEASURED['no'])['cursor'],['No',1484,528])
    def test_pick_presses_a_once_on_yes(self):
        g=Screen('yes')
        self.assertEqual(safety.pick(g,'Yes')['outcome'],'changed')
        self.assertEqual(g.pressed,['A'])
    def test_pick_moves_sideways(self):
        for at,label,keys in (('no','Yes',['LEFT','A']),('yes','No',['RIGHT','A'])):
            g=Screen(at)
            self.assertEqual(safety.pick(g,label)['outcome'],'changed')
            self.assertEqual((g.pressed,g.at),(keys,'done:'+('yes' if label=='Yes' else 'no')))
    def test_plain_a_on_the_question_stays_refused(self):
        g=Screen('yes')
        with self.assertRaises(safety.Stale):g.action('press','A')
        self.assertEqual(g.pressed,[])

class Photos(unittest.TestCase):
    def test_the_marked_photo_is_reported(self):
        self.assertEqual(state(MEASURED['photo0'])['cursor'],['L_player_00',450,270])

class Unnamed(unittest.TestCase):
    """Slumbering Weald (trial start2): the foe is called "???", which was taken for a question, and Fight was refused for good."""
    SCREEN={"frame": 54902, "pos": [0, 0, 0], "text": [["???", 1580, 66], ["Lv.", 1769, 68], ["???", 1832, 64], ["25/25", 134, 1020], ["Ember", 135, 954], ["Lv.", 369, 962], ["7", 387, 958], ["Fight", 1730, 895], ["Run", 1730, 1011]], "cursor": ["Fight", 1730, 895], "hp_bar_percent": {"own": 100.0, "opponent": 100.0}}
    def test_a_name_kept_back_is_no_question(self):
        self.assertFalse(safety.choices(self.SCREEN))
        for t in ('???','?','? ?'):self.assertFalse(safety.asks(t))
        for t in ('Will you switch your Pokémon?','What?!','Huh...?'):self.assertTrue(safety.asks(t))
    def test_a_question_beside_the_name_is_still_one(self):
        s=dict(self.SCREEN,text=self.SCREEN['text']+[['Will you switch your Pokémon?',950,918]])
        self.assertTrue(safety.choices(s))
    def test_the_alarm_sees_a_player_held_up(self):
        import status
        turns=[dict(kind='result',t=1000+20*i,state=self.SCREEN) for i in range(6)]
        self.assertTrue(status.same_screen(turns,1110))
        self.assertFalse(status.same_screen(turns[:4],1070))
        self.assertFalse(status.same_screen(turns+[dict(kind='result',t=1130,state=dict(self.SCREEN,text=[]))],1140))

if __name__=='__main__':unittest.main()
