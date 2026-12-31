"""A page the player has been shown can be answered (clean1, 12-29/30: the Bag's number box refused A for eleven turns)."""
import copy,json,sys,unittest
from pathlib import Path
from unittest.mock import patch
import bridge,host,replay,safety,turn
from test_link import Fake

PAGES={p['turn']:p['state'] for p in json.loads(Path(__file__).with_name('seen1230.json').read_text())}

def game(state,shown=None,log=None):
    """The script side and the device side of one turn on one still screen. Returns the game and what the device wrote."""
    e=bridge.Endpoint(Fake())
    e.fast=['bag','party','fight']
    screen=[state]
    def view():
        e.last=copy.deepcopy(screen[0])
        return [None,0]
    e.view=view
    view()
    sent=[]
    e.d.send=lambda *a:(sent.append(a),e.d.inputs.append([a[0],a[1],0,3]))
    g=turn.Remote()
    g.shown=shown
    g.read=lambda:copy.deepcopy(screen[0])
    g.raw=g.read
    g.frames=lambda n:None
    g.frame=lambda:screen[0]['frame']
    def call(key,*args):
        if key!='send':raise AssertionError(key)
        return e.call('send',json.loads(json.dumps(args)))
    g.link=patch('turn.call',call)
    return g,sent,screen

class Seen(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(sys.modules,sw=replay.sw))
        self.enterContext(patch('travel.track'))
        self.enterContext(patch('travel.attach',lambda s:s))

    def test_every_refused_page_can_be_answered_once_seen(self):
        for name,s in PAGES.items():
            if not s.get('text') or not safety.choices(s):continue
            with self.subTest(name):
                g,sent,_=game(s,shown=s)
                with g.link:g.action('press','A')
                self.assertEqual([a[:2] for a in sent],[('press',['A'])])

    def test_not_seen_not_first_or_changed_is_still_refused(self):
        s=PAGES['b272']
        late=dict(s,text=s['text']+[['Yes',1700,760],['No',1700,820]])
        moved=dict(s,cursor=[*s['cursor'][:2],s['cursor'][2]+144])
        for shown,now in ((None,s),(s,late),(moved,s),(dict(s,text=[]),s)):
            g,sent,_=game(now,shown=shown)
            g.log.append(['screen',[],now])  # no first command, so the older rule for a party row does not apply
            with g.link,self.assertRaises(safety.Stale):g.action('press','A')
            self.assertFalse(sent)
        # One answer. A repeated A into the same question is not one.
        g,sent,_=game(s,shown=s)
        with g.link:
            g.action('press','A')
            with self.assertRaises(safety.Stale):g.action('press','A')
        self.assertEqual(len(sent),1)

    def test_a_named_row_is_an_answer(self):
        g,sent,_=game(PAGES['b272'])
        with g.link:safety.pick(g,'Zip')
        self.assertEqual(len(sent),1)

    def test_number_set_with_a_direction_then_confirmed(self):
        s=PAGES['b274']
        for before,ok in ((['DOWN'],True),([],True),(['A'],False)):  # A opened the box: no answer yet
            g,sent,screen=game(s,shown=s if not before else None)
            with g.link:
                if before==['A']:
                    g.inputs.append(['press',['A'],0,3]);g.last_press=(False,1)
                for k in before:
                    if k!='A':g.action('press',k)
                n=len(sent)
                if ok:g.action('press','A')
                else:
                    with self.assertRaises(safety.Stale):g.action('press','A')
            self.assertEqual(len(sent)-n,int(ok),before)

    def test_number_box_that_came_up_unseen(self):
        """12-30 review: the box opened after the picture, or after a direction on another page, or shows another number."""
        s=PAGES['b274']
        one=dict(s,text=[['1',*r[1:]] if r==['5',1484,690] else r for r in s['text']])
        self.assertNotEqual(one['text'],s['text'])
        for shown in (None,PAGES['b272'],one):
            g,sent,_=game(s,shown=shown)
            with g.link,self.assertRaises(safety.Stale):g.action('press','A')
            self.assertFalse(sent)
        g,sent,screen=game(PAGES['b272'])
        with g.link:
            g.action('press','DOWN')
            screen[0]=s
            with self.assertRaises(safety.Stale):g.action('press','A')
        self.assertEqual(len(sent),1)

    def test_neighbour_at_the_same_height_is_another_row(self):
        s=dict(PAGES['b217'],cursor=['P_cursor_00',500,700])
        g,_,_=game(s)
        for x,same in ((520,True),(800,False)):
            g.shown=dict(s,cursor=['P_cursor_00',x,700])
            self.assertEqual(g.shown_page(s),same)

    def test_target_moved_since_the_picture(self):
        s=PAGES['b216']
        jet=next(r for r in s['text'] if r[0]=='Jet')
        g,sent,_=game(dict(s,cursor=jet),shown=s)
        with g.link,self.assertRaises(safety.Stale):g.action('press','A')
        self.assertFalse(sent)

    def test_device_keeps_its_own_check_without_the_mark(self):
        s=PAGES['b272']
        for mark,passes in (((),False),((True,),True),((1,),False)):
            with patch('safety.selection',lambda s:None):
                g,sent,_=game(s)
                with g.link:
                    if passes:turn.call('send','press',['A'],3,*mark)
                    else:
                        with self.assertRaises(safety.Stale):turn.call('send','press',['A'],3,*mark)
            self.assertEqual(len(sent),int(passes))

    def test_the_mark_does_not_stay(self):
        g,sent,screen=game(PAGES['b272'],shown=PAGES['b272'])
        with g.link:
            g.action('press','A')
            self.assertFalse(g.deliberate)

    def test_unreadable_max_row_uses_nothing(self):
        import toolkit
        rows=[['Max Flare',1540,600],['Max Guard',1540,700],['30/30',1760,700]]
        s=dict(text=rows,moves={'Max Flare':'','Max Guard':'30/30'},cursor=['Max Flare',1540,600])
        pressed=[]
        with patch.multiple(toolkit,create=True,moves=lambda:dict(outcome='moves',state=s),press=lambda *a:pressed.append(a) or s,
                            screen=lambda:s,wait=lambda n:s,battle_wait=lambda:dict(outcome='commands',state=s)):
            self.assertEqual(toolkit.max_move('Ember',1)['outcome'],'unavailable')
        self.assertFalse(pressed)

    def test_max_move_on_a_whole_list(self):
        import toolkit
        base=[('Ember',610,'25/25'),('Growl',700,'40/40'),('Tackle',818,'35/35')]
        maxed=[('Max Flare',610,'25/25'),('Max Guard',700,'40/40'),('Max Strike',818,'35/35')]
        def view(rows,at):return dict(frame=1,text=[t for n,y,p in rows for t in ([n,1540,y],[p,1760,y])],moves={n:p for n,y,p in rows},cursor=at)
        for hide,used in ((None,'Max Flare'),('Growl',None)):
            now=[view([r for r in base if r[0]!=hide],['Ember',1540,610])]
            pressed=[]
            def press(k):
                pressed.append(k)
                if k=='LEFT':now[0]=dict(now[0],cursor=['Dynamax',1400,500])
                elif k=='A' and now[0]['cursor'][0]=='Dynamax':now[0]=view(maxed,['Max Flare',1540,610])
                elif k=='A':now[0]=dict(frame=2,text=[],cursor=None)
                return now[0]
            with patch.multiple(toolkit,create=True,moves=lambda:dict(outcome='moves',state=now[0]),press=press,screen=lambda:now[0],
                                wait=lambda n:now[0],battle_wait=lambda:dict(outcome='commands',state=now[0])):
                r=toolkit.max_move('Ember')
            self.assertEqual(r.get('used'),used,r)
            self.assertEqual(pressed,['LEFT','A','A'] if used else [])

    def test_words_behind_the_code_do_not_cost_the_turn(self):
        import player
        for tail in ('',' ',' end?',' end of text dmv 1011??','css\nContext check? \n```','\u2063ypad?'):
            thought,code,_,error=player.parse('I go north.\n```python\nstick(0,1,40)\nscene()\n```'+tail)
            self.assertEqual((thought,code,error),('I go north.','stick(0,1,40)\nscene()\n',None),tail)
        self.assertIsNone(player.parse('No code here.')[1])
        self.assertIsNone(player.parse('```python\nstick(0,1')[1])  # cut off in the middle: not run

    def test_the_tools_load_as_the_players_get_them(self):
        import extensions
        extensions.validate(Path(host.__file__).with_name('toolkit.py').read_text())

    def test_a_blink_at_the_end_is_not_what_the_player_is_shown(self):
        """clean5 b 407: refused on the swap page, last look empty, so the A on that page was refused once more in the next turn."""
        import io
        page=PAGES['b272'];looks=[dict(page,text=[],cursor=None)]*3+[page]
        class Blinking(turn.Remote):
            def execute(self,*a):return {}
            def read(self):raise safety.Stale('Swap destination changed')
            def raw(self):return copy.deepcopy(looks.pop(0) if len(looks)>1 else looks[0])
        out=io.StringIO()
        q=json.dumps(dict(code='press("A")',first_id=1,walls=[]))+'\n'
        # main() puts the turn's own ways to the device into these modules
        for where,name in ((host,'events'),(turn.capture,'tracker'),(turn.travel,'WALLS')):self.enterContext(patch.object(where,name,getattr(where,name)))
        with patch.object(turn,'Remote',Blinking),patch('sys.stdin',io.StringIO(q)),patch('sys.stdout',out),patch('time.sleep'):turn.main()
        state=json.loads(out.getvalue().splitlines()[-1])[1]['state']
        self.assertEqual(len(state['text']),len(page['text']))

    def test_the_device_limit_in_the_last_looks_does_not_end_the_turn(self):
        """clean6 b 133, clean7 a 50: the device's own cutoff came while the last screen was looked at, and the turn's program died."""
        import io
        page=PAGES['b272'];empty=dict(page,text=[],cursor=None)
        for looks in ([safety.Stale('cutoff'),page],[empty,safety.Stale('cutoff'),page],[empty,safety.Stale('cutoff'),empty]):
            left=list(looks)
            class Cut(turn.Remote):
                def execute(self,*a):return {}
                def read(self):raise safety.Stale('No new position')
                def raw(self):
                    v=left.pop(0) if len(left)>1 else left[0]
                    if isinstance(v,Exception):raise v
                    return copy.deepcopy(v)
            out=io.StringIO()
            q=json.dumps(dict(code='wait(1)',first_id=1,walls=[]))+'\n'
            for where,name in ((host,'events'),(turn.capture,'tracker'),(turn.travel,'WALLS')):self.enterContext(patch.object(where,name,getattr(where,name)))
            with patch.object(turn,'Remote',Cut),patch('sys.stdin',io.StringIO(q)),patch('sys.stdout',out),patch('time.sleep'):turn.main()
            kind,answer=json.loads(out.getvalue().splitlines()[-1])
            self.assertEqual((kind,answer['result']['stopped']),('done','No new position'))
            self.assertEqual(answer['state']['text'],looks[-1]['text'])

if __name__=='__main__':unittest.main()
