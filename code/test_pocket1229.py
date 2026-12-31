import unittest,sys
from unittest.mock import patch
import menus,host,replay,swift

Smenu = {'frame': 10522, 'text': [['Hop is waiting for you! Better head outside!', 960, 938], ['Check map', 1296, 851], ['BAG', 256, 396], ['SAVE', 608, 396], ['TOWN MAP', 960, 396], ['Confirm', 1662, 1057], ['Save', 1849, 1057], ['Quit', 1992, 1057], ['OPTIONS', 1312, 396], ['Expansion Pass', 1728, 953]], 'cursor': ['P_cursor_00', 208, 182], 'pos': [2445, 2, 850]}
S47160 = {'frame': 47160, 'text': [['Potion', 1238, 256], ['×', 1612, 256], ['5', 1672, 256], ['\ue300  31,760', 1804, 37], ['YOUR MONEY', 1608, 37], ['Medicine', 1390, 182], ['Potion', 1036, 848], ['A spray-type medicine for treating wounds. It can\nbe used to restore 20 HP to a single Pokémon.', 1256, 952], ['Confirm', 1615, 1057], ['Back', 1989, 1057], ['17', 276, 262], ['/', 272, 262], ['Favorite', 1802, 1057], ['28', 337, 262], ['Lv. 8', 548, 263], ['Ace', 363, 195], ['20', 276, 406], ['/', 272, 406], ['20', 337, 406], ['Lv. 5', 548, 407], ['Snap', 363, 339]], 'cursor': ['Medicine', 1390, 182], 'pos': [32635, -1026, 33219]}
S47704 = {'frame': 47704, 'text': [['Potion', 1238, 256], ['×', 1612, 256], ['5', 1672, 256], ['\ue300  31,760', 1804, 37], ['YOUR MONEY', 1608, 37], ['Medicine', 1390, 182], ['Potion', 1036, 848], ['A spray-type medicine for treating wounds. It can\nbe used to restore 20 HP to a single Pokémon.', 1256, 952], ['17', 276, 262], ['/', 272, 262], ['28', 337, 262], ['Lv. 8', 548, 263], ['Ace', 363, 195], ['20', 276, 406], ['/', 272, 406], ['20', 337, 406], ['Lv. 5', 548, 407], ['Snap', 363, 339], ['Use this item', 1599, 669], ['Give to a Pokémon', 1599, 729], ['Cancel', 1599, 789], ['Confirm', 1615, 1057], ['Back', 1989, 1057], ['Favorite', 1802, 1057]], 'cursor': ['Use this item', 1599, 669], 'pos': [32635, -1026, 33219]}
S48156 = {'frame': 48156, 'text': [['Potion', 1238, 256], ['×', 1612, 256], ['5', 1672, 256], ['\ue300  31,760', 1804, 37], ['YOUR MONEY', 1608, 37], ['Medicine', 1390, 182], ['Potion', 1036, 848], ['A spray-type medicine for treating wounds. It can\nbe used to restore 20 HP to a single Pokémon.', 1256, 952], ['17', 276, 262], ['/', 272, 262], ['28', 337, 262], ['Lv. 8', 548, 263], ['Ace', 363, 195], ['20', 276, 406], ['/', 272, 406], ['20', 337, 406], ['Lv. 5', 548, 407], ['Snap', 363, 339], ['Which Pokémon will you use it on?', 1412, 908], ['Confirm', 1802, 1057], ['Back', 1989, 1057]], 'cursor': ['Ace', 363, 195], 'pos': [32635, -1026, 33219]}
S48620 = {'frame': 48620, 'text': [['Confirm', 1802, 1057], ['Back', 1989, 1057], ['Potion', 1238, 256], ['×', 1612, 256], ['5', 1672, 256], ['\ue300  31,760', 1804, 37], ['YOUR MONEY', 1608, 37], ['Medicine', 1390, 182], ['Potion', 1036, 848], ['A spray-type medicine for treating wounds. It can\nbe used to restore 20 HP to a single Pokémon.', 1256, 952], ['28', 276, 262], ['/', 272, 262], ['28', 337, 262], ['Lv. 8', 548, 263], ['Ace', 363, 195], ['20', 276, 406], ['/', 272, 406], ['20', 337, 406], ['Lv. 5', 548, 407], ['Snap', 363, 339], ['Ace’s HP was restored by', 1412, 908], ['11 points.', 1412, 968]], 'cursor': ['P_cursor_00', 1852, 971], 'pos': [32635, -1026, 33219]}
S152493 = {'frame': 152493, 'text': [['Give to a Pokémon', 1599, 729], ['Cancel', 1599, 789], ['Charcoal', 1238, 256], ['×', 1612, 256], ['1', 1672, 256], ['\ue300  33,324', 1804, 37], ['YOUR MONEY', 1608, 37], ['Confirm', 1615, 1057], ['Other Items', 1390, 182], ['Back', 1989, 1057], ['Charcoal', 1036, 848], ['Favorite', 1802, 1057], ['An item to be held by a Pokémon. It’s a combustible\nfuel that boosts the power of Fire-type moves.', 1256, 952], ['37', 276, 262], ['/', 272, 262], ['37', 337, 262], ['Lv. 12', 548, 263], ['Ace', 363, 195], ['26', 276, 406], ['/', 272, 406], ['26', 337, 406], ['Lv. 8', 548, 407], ['Snap', 363, 339], ['29', 276, 550], ['/', 272, 550], ['29', 337, 550], ['Lv. 10', 548, 551], ['Spade', 363, 483], ['23', 276, 694], ['/', 272, 694], ['23', 337, 694], ['Lv. 8', 548, 695], ['Frost', 363, 627]], 'cursor': ['Give to a Pokémon', 1599, 729], 'pos': [31300, 2100, 8970]}
S153370 = {'frame': 153370, 'text': [['Charcoal', 1238, 256], ['×', 1612, 256], ['1', 1672, 256], ['\ue300  33,324', 1804, 37], ['YOUR MONEY', 1608, 37], ['Other Items', 1390, 182], ['Charcoal', 1036, 848], ['An item to be held by a Pokémon. It’s a combustible\nfuel that boosts the power of Fire-type moves.', 1256, 952], ['37', 276, 262], ['/', 272, 262], ['37', 337, 262], ['Lv. 12', 548, 263], ['Ace', 363, 195], ['26', 276, 406], ['/', 272, 406], ['26', 337, 406], ['Lv. 8', 548, 407], ['Snap', 363, 339], ['29', 276, 550], ['/', 272, 550], ['29', 337, 550], ['Lv. 10', 548, 551], ['Spade', 363, 483], ['23', 276, 694], ['/', 272, 694], ['23', 337, 694], ['Lv. 8', 548, 695], ['Frost', 363, 627], ['Which Pokémon do you want to give this item to?', 1412, 908], ['Confirm', 1802, 1057], ['Back', 1989, 1057]], 'cursor': ['Ace', 363, 195], 'pos': [31300, 2100, 8970]}
S153918 = {'frame': 153918, 'text': [['Empty', 1390, 500], ['Back', 1989, 1057], ['\ue300  33,324', 1804, 37], ['YOUR MONEY', 1608, 37], ['Other Items', 1390, 182], ['37', 276, 262], ['/', 272, 262], ['37', 337, 262], ['Lv. 12', 548, 263], ['Ace', 363, 195], ['26', 276, 406], ['/', 272, 406], ['26', 337, 406], ['Lv. 8', 548, 407], ['Snap', 363, 339], ['29', 276, 550], ['/', 272, 550], ['29', 337, 550], ['Lv. 10', 548, 551], ['Spade', 363, 483], ['23', 276, 694], ['/', 272, 694], ['23', 337, 694], ['Lv. 8', 548, 695], ['Frost', 363, 627]], 'cursor': None, 'pos': [31300, 2100, 8970]}
S217029 = {'frame': 217029, 'text': [['Pancham', 1580, 66], ['Lv.', 1790, 68], ['13', 1832, 64], ['24/34', 134, 1020], ['Jet', 135, 954], ['Lv.', 345, 962], ['10', 387, 958], ['Potion', 1238, 256], ['×', 1612, 256], ['4', 1672, 256], ['\ue300  37,324', 1804, 37], ['YOUR MONEY', 1608, 37], ['Medicine', 1390, 182], ['Potion', 1036, 848], ['A spray-type medicine for treating wounds. It can\nbe used to restore 20 HP to a single Pokémon.', 1256, 952], ['24', 276, 262], ['/', 272, 262], ['34', 337, 262], ['Lv. 10', 548, 263], ['Jet', 363, 195], ['27', 276, 406], ['/', 272, 406], ['27', 337, 406], ['Lv. 10', 548, 407], ['Frost', 363, 339], ['31', 276, 550], ['/', 272, 550], ['31', 337, 550], ['Lv. 11', 548, 551], ['Spade', 363, 483], ['15', 276, 694], ['/', 272, 694], ['41', 337, 694], ['Lv. 14', 548, 695], ['Ace', 363, 627], ['21', 276, 838], ['/', 272, 838], ['30', 337, 838], ['Lv. 10', 548, 839], ['Snap', 363, 771], ['Confirm', 1615, 1057], ['Back', 1989, 1057], ['Favorite', 1802, 1057]], 'cursor': ['Medicine', 1390, 182], 'pos': [0, 0, 0], 'hp_bar_percent': {'own': 70.5, 'opponent': 70.0}}
S49441 = {'frame': 49441, 'text': [['Potion', 1238, 256], ['×', 1612, 256], ['6', 1672, 256], ['\ue300  32,820', 1804, 37], ['YOUR MONEY', 1608, 37], ['Medicine', 1390, 182], ['Potion', 1036, 848], ['A spray-type medicine for treating wounds. It can\nbe used to restore 20 HP to a single Pokémon.', 1256, 952], ['32', 276, 262], ['/', 272, 262], ['32', 337, 262], ['Lv. 10', 548, 263], ['Dash', 363, 195], ['25', 276, 406], ['/', 272, 406], ['25', 337, 406], ['Lv. 8', 548, 407], ['Jet', 363, 339], ['27', 276, 550], ['/', 272, 550], ['27', 337, 550], ['Lv. 8', 548, 551], ['Reef', 363, 483], ['Confirm', 1615, 1057], ['Back', 1989, 1057], ['Favorite', 1802, 1057]], 'cursor': ['Medicine', 1390, 182], 'pos': [38119, 3931, 115970]}

# night1/a, plus start3/b frame 49441. Transitions are driven by actual button writes.
class Pocket(unittest.TestCase):
    def run_menu(self,steps,operation,keys):
        field=dict(frame=0,pos=[5,0,5],cursor=None,text=[])
        tape=replay.Tape(dict(state=field,timeline=[[0,i,s] for i,s in enumerate([Smenu,*steps,Smenu,field],1)]))
        game=host.Game(tape)
        game.raw=tape.row
        game.protect=True
        game.quick=swift.Frames(['dialog','bag','x'])
        with patch.dict(sys.modules,sw=replay.sw),patch('travel.track'):
            result=operation(game)
        self.assertEqual([r[0] for r in tape.trace],list(keys),result.get('reason'))
        self.assertEqual(result['outcome'],'done')
        self.assertEqual(menus.kind(result['state']),'field')
        return result

    def test_inventory(self):
        for page,stock in [(S49441,{'Potion':6}),(S153918,{})]:
            with self.subTest(stock=stock):
                result=self.run_menu([page],menus.inventory,'XABB')
                self.assertEqual(result['bag'],stock)
                self.assertTrue(result['party'])

    def test_use(self):
        # Model the return after the recorded healing message with the new count and HP.
        after=dict(S47160,text=[[{'5':'4','17':'28'}.get(t,t),x,y] for t,x,y in S47160['text']])
        result=self.run_menu([S47160,S47704,S48156,S48620,after],lambda g:menus.use_item(g,'Potion','Ace'),'XAAAAABB')
        self.assertEqual(result['left'],4)
        self.assertEqual(result['used'][0]['hp'],[17,28])

    def test_battle_during_hud_gap(self):
        # Hide both the HP bars and the opponent header during a redraw.
        for pos in ([0,0,0],[20000,0,20000]):
            for s in (S217029,S153918):
                bare=dict(s,hp_bar_percent=None,pos=pos,text=[r for r in s['text'] if r[2]>100 or r[0]=='YOUR MONEY'])
                self.assertIsNone(menus.kind(bare))

    def test_shop(self):
        # night1/a frame 235093, followed by a modelled sale popup over a field list.
        shop=dict(text=[['Welcome to the Poké Mart!',950,918],['May I help you?',950,996],
                        ['I’m here to buy',1664,669],['I’m here to sell',1664,729],['No, thanks',1664,789]],
                  pos=[1318,2,938],cursor=['I’m here to sell',1664,729])
        self.assertIsNone(menus.kind(shop))
        self.assertIsNone(menus.kind(dict(S49441,text=S49441['text']+[['Sell',1599,729]])))

    def test_other_pages(self):
        for page,kind in [(S47704,'item'),(S48156,'target'),(S48620,'message'),(S152493,None),
                          (S153370,None),(S217029,'pack'),(dict(S217029,hp_bar_percent=None),None),
                          (dict(S49441,text=S49441['text']+[['Sell',1599,729],['Cancel',1599,789]]),None)]:
            self.assertEqual(menus.kind(page),kind,page['frame'])
