import unittest
from unittest.mock import patch
import host,replay,swift,safety

Speech = {'frame': 20302, 'text': [['What is it today, Leon?', 950, 918], ['???', 536, 823]], 'cursor': ['L_cursor_00', 1511, 1010], 'pos': [1210, 0, 1210], 'next_page': True}
Shop = {'frame': 35752, 'text': [['Potion', 1210, 147], ['\ue300200', 1680, 147], ['Antidote', 1210, 233], ['\ue300200', 1680, 233], ['Burn Heal', 1210, 319], ['\ue300200', 1680, 319], ['Ice Heal', 1210, 405], ['\ue300200', 1680, 405], ['Awakening', 1210, 491], ['\ue300200', 1680, 491], ['Paralyze Heal', 1210, 577], ['\ue300200', 1680, 577], ['Revive', 1210, 663], ['\ue3002,000', 1680, 663], ['YOUR MONEY', 1520, 46], ['\ue300  31,400', 1780, 46], ['Potion', 938, 838], ['×', 1752, 946], ['5', 1812, 946], ['A spray-type medicine for treating wounds. It can\nbe used to restore 20 HP to a single Pokémon.', 1208, 946], ['21', 1484, 690], ['×', 1424, 690], ['\ue3004,200', 1724, 690], ['Quit', 1992, 1057], ['Confirm', 1805, 1057], ['So how many Potions?', 950, 918]], 'cursor': None, 'pos': [1302, 2, 922]}

# start3/a engineering 1-2 and 2-1. Rows model a question that develops into a choice.
class Quick(host.Game):
    protect=True
    def __init__(self,s):
        super().__init__(s)
        self.quick=swift.Frames(['dialog'])

def keys(page,timeline=(),code="press('A')"):
    with patch.object(host,'Game',Quick):
        result=replay.run(dict(state=page,timeline=list(timeline),code=code))
    return [r[0] for r in result['trace']]

class Confirm(unittest.TestCase):
    def test_question(self):
        gone=dict(Speech,text=[],cursor=None,next_page=False)
        rows=dict(Speech,text=Speech['text']+[['Yes',1450,640],['No',1450,710]],cursor=['Yes',1450,640],next_page=False)
        for code in ("press('A')",'advance()','scene(60)','battle_wait()'):
            for at in (3,12,17,23):
                self.assertEqual(keys(Speech,[[at,0,rows]],code),[])
            self.assertEqual(keys(Speech,[[0,1,gone]],code),['A'])

    def test_changed_or_unpositioned_speech(self):
        self.assertEqual(keys(dict(Speech,pos=[0,0,0])),[])
        for changed in (dict(Speech,pos=[5,0,5]),dict(Speech,cursor=None,next_page=False),
                        dict(Speech,text=[['Really?',950,918],['Hop',536,823]])):
            self.assertEqual(keys(Speech,[[17,0,changed]]),[])

    def test_quantity(self):
        ask=dict(Shop,text=[['Is that OK?' if 'how many' in t else t,x,y] for t,x,y in Shop['text']])
        rows=dict(ask,text=ask['text']+[['Yes',1450,640],['No',1450,710]],cursor=['Yes',1450,640])
        half=dict(Shop,text=[['20' if t=='21' else t,x,y] for t,x,y in Shop['text']])
        for page in (ask,rows,half,dict(Shop,text=Shop['text']+[['Yes',1450,640]])):
            self.assertEqual(keys(page),[])
        self.assertEqual(keys(Shop),['A'])
        self.assertEqual(keys(Shop,[[0,1,ask],[40,1,rows]],"press('A');press('A')"),['A'])

    def test_punctuation_in_dialogue(self):
        self.assertTrue(safety.choices(dict(Speech,text=[['????',950,918]])))

    def test_icons(self):
        # start2/a 1-1. Keep the recorded grid, cursor motion and blank interval.
        menu = {'pos': [607, 2, 695], 'cursor': ['P_cursor_00', 217, 182], 'frame': 12007, 'text': [['SAVE', 256, 396], ['TOWN MAP', 608, 396], ['OPTIONS', 960, 396], ['Expansion Pass', 1728, 953], ['Sure you haven’t forgotten anything you might\nneed before you set out?', 960, 938], ['Check map', 1296, 851], ['Confirm', 1662, 1057], ['Save', 1849, 1057], ['Quit', 1992, 1057]]}
        mid=dict(menu,cursor=['P_cursor_00',574,182])
        end=dict(menu,cursor=['P_cursor_00',906,182])
        path=[[43,1,mid],[86,2,dict(menu,text=[],cursor=None)],[91,2,end]]
        self.assertEqual(keys(menu,path,'pick("OPTIONS")'),['RIGHT','RIGHT','A'])
        for name in ('BAG','Check map','Quit'):
            self.assertEqual(keys(menu,[],f'pick({name!r})'),[])
