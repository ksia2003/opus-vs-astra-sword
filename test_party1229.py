"""The live party of a new game (12-29, start1: "the party being played cannot be read" 29 times) and the end of a run.
The bytes were read from the running game (fix1229d): six live records, then the save's copy. No game, no model."""
import base64,json,struct,tempfile,time,unittest,zlib
from pathlib import Path
import nuzlocke,rules
from audit_rules import pack

# loaded_one, loaded_two: the start1 saves of lanes a and b just loaded. starter: a new game, the first Pokemon just named,
# nothing saved yet. weald: the same game later, where the never filled places hold another nobody than before.
MEASURED=dict(
    loaded_one='eNrL4u7uZWBYf7w9plzTTevwp/h7zH8ThC3DitbGfbrl+6N50bKDu8+9PHXj0h2LhR4bG7/wrz6zfN+McxKzzZ6wOR28et9r4/P+KD6tF11iam+EfwQmfJn/80p0VuPWifO9Vn1yPZ919nIXl23I9ehbRp+DFp2S+vg6KludY5EX++TtNx0vpt/tv3mzy7XTb5+2ya7pOjs6L/5qFTn4uXO/bltPcE6W+sb0kDn7OUXZYw8ZT3qi8+6Anc1XpuQFgablFle3LDhfqvWlMdePJ11cqrbvcOALK2uPnezfPS+maYk0t4c4FG/l6Zfpv1Cs5HI0QFJbf4d3ztcOwfVRdW+veoYUuWx4Nq2p1Pj/J+ct/Y8by24+ius02ugjK897hHXm1ZzEymsFM2S7z61Ss36THeu3ck65TXzOJqvzT6Ks/7dGfAp74/iqS2DTXUn1bTsedMa/W8xSzvQxgZEBDBQgFMN/IOBgYGbYEBXIVADkr5ju1FMEpAWmQWiocgYLKC2Apm9tfL7mFxGJZJ/7nH/1ha3DNKDyO9DUOUDNf1DC6AAy9wLUHpg6DgbiQAPUHJi7FsyAmAMz1wMqwQJz9yxUeZj7mWAGoskroLnnApSGmQvzDwSABOteFgZtMHTqO/Po6Prb6cZ/dN7H/Tl66tpr25l7qpafvhZbMXGZem/iJLEd52PNGwxqHH57CBs9/7f4fqbtvGRN2d5X05IyJk1f7CnDnLfKsHPV0cuvDt9sOvYgZoq1X3yUhsrm3w/391XXMxxx8Dhxcf82C+sJyr+Va032MdzKKjh6v2WXyJOFCdraFv0LtiU4molxfvDeyqe2Yptz9emf7zOurI8v2Xc48cHUGR9bdgkmqTScObJ80fbQFTEyTous2ljXXhKU3PA3/KVfwi5pVz3xlSaTddM4dQUfLCxxOlLMra38yVkjZFnCaacDSdcyC6N7z9pObt+4QFLwZl3alpnfrGqZ971x+FC5sXXrnQ0XT/68w71s8fPqZa+vrF7Z/tTlEjvr6XnfLqvweTD8OV0wvyFfp/904Cdj/7YsTu/vBS9iD2Q9f61bZJMhYEEoPcLiDxbPhNIjI0Ppy5KgrYbufScfHQDGB7HpMWEWddKjwWz86fHEHPzpccKc0fQ4mNMjLP5g8Uyr9PhhDnXS44G5+NNjxHz86VFh/mh6HMzpERZ/sHimVXpsmE+d9BiwAH96fLEQf3rcsHA0PQ7m9AiLP1g80yo9CiyiTnp8sAh/eqxYgj89OiwZTY+DOT3C428RddOjh30oSnpcsITM9Ag1hxFN3FVNqeXJnE+nC5ZCzGUQY0hhxiKPi48uDqNh6XEDE6p/skb711TpX6P3h0fzOXXyOXq+HA3X0XAdDdfRcB0NV9qEKwAZTjOE',
    loaded_two='eNoLzrbYysDAMvdY7o5/sp2H9Fi9qr7P+OuyNkPr1u0Dfg3nayoluuTOiz8VrJk2Y9kUjuBjD8QuTizSu7P2goa2j53a3qTAuz+XOT4x8N9/wGHzvqP8O6aypXw6+yTmRC/zio2/1oRwmj8w3uC47oLh0e5ulrAtIknyb7fYBYhGJl9Lqjmj7b1sya7UnnnbDl2tP9ftw3393ukDEht2f/Nebz9TunKnjvf+Ras/fSoSWLTmP3PC12cyNrcf3Her2HzL9N6U35F7ly++wZpyg7X8wBN96+7Tlw/OVmUWFphxbkHWy418h7pXPxFzzor+q7K7TMD1WCVT97OEu71lad9Zbe9Pytv07umvqw1r9feEep/gPPTviehtHikvzjlX3Bmf1YlrCH7KjFtSe+u0UNrBjMM2K6d0RmjU2IWYdk4/pzODY062ly9T5fpvn9rLmGs33XKxWngxor941ssERgYwUIBQDP+BgIOBmWFDVCBTAZC/YrpTTxGQFpgGoaHKGSygtACavjd5C/4tPrn6KZt34feLf13XakDld6Cpc4Ca/6CE0QFk7gWoPTB1HAzEgQaoOTB3LZgBMQdmrgdUggXm7lmo8jD3M8EMRJNXQHPPBSgNMxfmn5ZzukcZGBaealXn5v9o6j7JtfJn02eBOXs7xL9IhB/oT765ftPPabLf182e/+ze4SD3VwkWXIeZM9/XVX2NO2njpdd+uUx3EY+W5FW2kJj3fzvLptUoieZ+9cn+bKQ3+VF778RAiTtTFH7oHparXdrS6+Qr7OAh9pRthnLCdK74Z0wH3tw1UfU4/vztzTRFlwWr/t0su5i7ofx/4NTqeNlHe8reaSq7/4rg2/LmwNqtBjOuTRYoObdXYOH/D3e8Iy3q/j/bIH9h6XmdTwHsVh0e8/P81d+s6DE4/9ujl2FSZfd/jgVbcyMUNpZXXayzrZuxI/Q274w7ocWum6ZItF13N/rCVMzM1bphjuQB2aIj2nPaTnulMsrsuRsfz9G95nRWgPf9H88Xzp/sKCHYMSXQ+paVcpTuz84M1fOll6ekHnbez2vh7yK586be5v/vbsRYc3WE9q95P5FQeoTFHyyeCaXHRnUJ/t+m/pOcKj82/QbGB7HpMWEWddKjwWz86fHEHPzpccIc8tIjBIAE614WBm0wdOo78+jo+tvpxn903sf9OXrq2mvbmXuqlp++FlsxcZl6b+IksR3nY80bDGocfnsIGz3/t/h+pu28ZE3Z3lfTkjImTV/sKcOct8qwc9XRy68O32w69iBmirVffJSGyubfD/f3VdczHHHwOHFx/zYL6wnKv5VrTfYx3MoqOHq/ZZfIk4UJ2toW/Qu2JTiaiXF+8N7Kp7Zim3P16Z/vM66sjy/ZdzjxwdQZH1t2CSapNJw5snzR9tAVMTJOi6zaWNdeEpTc8Df8pV/CLmlXPfGVJpN10zh1BR8sLHE6UsytrfzJWSNkWcJppwNJ1zILo3vP2k5u37hAUvBmXdqWmd+sapn3vXH4ULmxdeudDRdP/rzDvWzx8+plr6+sXtn+1OUSO+vped8uq/B5MPw5XTC/IV+n/3TgJ2P/tixO7+8FL2IPZD1/rVtkkyFgQSg9wuIPFs+E0iMjQ+nLkqCthu59Jx8dAMYHsenxwxzqpMcDc/Gnx4j5+NOjwvzR9DiY0yMs/mDxTKv02DCfOukxYAH+9PhiIf70uGHhaHoczOkRFn+weKZVehRYRJ30+GAR/vRYsQR/enRYMpoeB3N6hMffIuqmRw/7UJT0uGAJmekRag4jmrirmlLLkzmfThcshZjLIMaQwoxFHhcfXRxGw9LjBiZU/wSP9q+p0r9G7w+P9hOp009E79eNlp/UKT/Ry7vRcB0N19FwHQ1XACJpPAY=',
    starter='eNrbpz99NgOD5atPlaX35XbNSdg8Pdr6xKrvjBYNqYGqO83/3ZcX3e5mkGAuN9NioUZuxJOSRi89DV29F71XJT6f83583P7x8rUWFuZCu4xCnMq25t/uLbZOF/WJNDzXu2dhl8PT07H1nVWMqrOqE1JP8jSF9Cq3fEnwX/AxT9809/s7QRvOR91NbpUnfDa+efjhvM+ReUlz/huuMeWbuELlEkvc1eTXSjvi93wrSCg5OmVLZ2rimk8HVRea8SYEf6+7/Py/bHT1qgd267r7V05YfOpNobrAKXbBL6oPjxlIRciv4rMo/civHtRt3aPX/fX/p9muN4K/WyVPsVYu0TM7lvxSxfOU2Z+nxRzrrvsLTTrVGOMfsbHm7wrPyYnnfSfEv3kuo672WHGe5FoBQcMeZSdPs267a6+dFkfvupkvscjM0XsJmxbn9/wKx8TZe19KyPkFVq9m/pnAyAAGChCK4T8QcDAwM2yICmQqAPJXTHfqKQLSAtMgNFQ5gwWUFkDTd6sq4b7a6uuedtODrJtXfWXUgMrvQFPnADX/QQmjA8jcC1B7YOo4GIgDDVBzYO5aMANiDsxcD6gEC8zds1DlYe5nghmIJq+A5p4LUBpmLsw/CFPqXhYGbTB06jvz6Oj62+nGf3Tex/05euraa9uZe6qWn74WWzFxmXpv4iSxHedjzRsMahx+ewgbPf+3+H6m7bxkTdneV9OSMiZNX+wpw5y3yrBz1dHLrw7fbDr2IGaKtV98lIbK5t8P9/dV1zMccfA4cXH/NgvrCcq/lWtN9jHcyio4er9ll8iThQna2hb9C7YlOJqJcX7w3sqntmKbc/Xpn+8zrqyPL9l3OPHB1BkfW3YJJqk0nDmyfNH20BUxMk6LrNpY114SlNzwN/ylX8IuaVc98ZUmk3XTOHUFHywscTpSzK2t/MlZI2RZwmmnA0nXMguje8/aTm7fuEBS8GZd2paZ36xqmfe9cfhQubF1650NF0/+vMO9dPHz6mWvr6xe2f7U5RI76+l53y6r8Hkw/DldML8hX6f/dOAnY/+2LE7v7wUvYg9kPX+tW2STIWBBKD3C4g8Wz4TSIyND6cuSoK2G7n0nHx0Axgex6TFhFnXSo8Fs/OnxxBz86XHCnNH0OJjTIyz+YPFMq/T4YQ510uOBufjTY8R8/OlRYf5oehzM6REWf7B4plV6bJhPnfQYsAB/enyxEH963LBwND0O5vQIiz9YPNMqPQosok56fLAIf3qsWII/PTosGU2Pgzk9wuNvEXXTo4d9KEp6XLCEzPQINYcRTdxVTanlyZxPpwuWQsxlEGNIYcYij4uPLg6jYelxAxO29Mg4mh7h6XEZWekRPf2MhutouI6G62i4jobraLgOpXAFAJPZK5g=',
    weald='eNrbpz99NgOD5atPlaX35XbNSdg8Pdr6xKrvjBYNqYGqO83/3ZcX3e5mkGAuN9NioUZuxJOSRi89DV29F71XJT6f83583P7x8rUWFuZCu4xCnMq25t/uLbZOF/WJNDzXu2dhl8PT07H1nVWMqrOqE1JP8jSF9Cq3fEnwX/AxT9809/s7QRvOR91NbpUnfDa+efjhvM+ReUlz/huuMeWbuELlEkvc1eTXSjvi93wrSCg5OmVLZ2rimk8HVRea8SYEf6+7/Py/bHT1qgd267r7V05YfOpNobrAKXbBL6oPjxlIRciv4rMo/civHtRt3aPX/fX/p9muN4K/WyVPsVYu0TM7lvxSxfOU2Z+nxRzrrvsLTTrVGOMfsbHm7wrPyYnnfSfEv3kuo672WHGe5FoBQcMeZSdPs267a6+dFkfvupkvscjM0XsJmxbn9/wKx8TZe19KyPkFVq9m/pnAyAAGChCK4T8QcDAwM2yICmQqAPJXTHfqKQLSAtMgNFQ5gwWUFkDTd6sq4b7a6uuedtODrJtXfWXUgMrvQFPnADX/QQmjA8jcC1B7YOo4GIgDDVBzYO5aMANiDsxcD6gEC8zds1DlYe5nghmIJq+A5p4LUBpmLsw/EAASrHtZGLTB0KnvzKOj62+nG//ReR/35+ipa69tZ+6pWn76WmzFxGXqvYmTxHacjzVvMKhx+O0hbPT83+L7mbbzkjVle19NS8qYNH2xpwxz3irDzlVHL786fLPp2IOYKdZ+8VEaKpt/P9zfV13PcMTB48TF/dssrCco/1auNdnHcCur4Oj9ll0iTxYmaGtb9C/YluBoJsb5wXsrn9qKbc7Vp3++z7iyPr5k3+HEB1NnfGzZJZik0nDmyPJF20NXxMg4LbJqY117SVByw9/wl34Ju6Rd9cRXmkzWTePUFXywsMTpSDG3tvInZ42QZQmnnQ4kXcssjO49azu5feMCScGbdWlbZn6zqmXe98bhQ+XG1q13Nlw8+fMO97LFz6uXvb6yemX7U5dL7Kyn5327rMLnwfDndMH8hnyd/tOBn4z927I4vb8XvIg9kPX8tW6RTYaABaH0CIs/WDwTSo+MDKUvS4K2Grr3nXx0ABgfxKbHhFnUSY8Gs/GnxxNz8KfHCXNG0+NgTo+w+IPFM63S44c51EmPB+biT48R8/GnR4X5o+lxMKdHWPzB4plW6bFhPnXSY8AC/OnxxUL86XHDwtH0OJjTIyz+YPFMq/QosIg66fHBIvzpsWIJ/vTosGQ0PQ7m9AiPv0XUTY8e9qEo6XHBEjLTI9QcRjRxVzWllidzPp0uWAoxl0GMIYUZizwuPro4jIalxw1Mo+mRFukRPf2MhutouI6G62i4jobraLgOpXAFAI6dK5g=',
)

LIVES,SAVES=6*rules.STEP,6*rules.SIZE
def measured(name):
    raw=zlib.decompress(base64.b64decode(MEASURED[name]))
    return raw[:LIVES],raw[LIVES:]
def slot(live,i):return live[i*rules.STEP:(i+1)*rules.STEP]
def put(live,i,record):return live[:i*rules.STEP]+record+live[(i+1)*rules.STEP:]

def hurt(record,hp):
    """The same real record with other HP."""
    constant=struct.unpack_from('<I',record)[0]
    order=rules.ORDER[(constant>>13&31)%24]
    mixed=rules.crypt(record[8:0x148],constant)
    body=bytearray(b''.join(mixed[80*order.index(c):80*order.index(c)+80] for c in 'ABCD'))
    struct.pack_into('<H',body,0x8A-8,hp)
    mixed=b''.join(body[80*'ABCD'.index(c):80*'ABCD'.index(c)+80] for c in order)
    return record[:6]+struct.pack('<H',sum(struct.unpack('<160H',body))&0xffff)+rules.crypt(mixed,constant)+record[0x148:]

def left_by_deposit():
    """What a deposit leaves (test_trial1229, read from the game): a whole record of nobody with every field zero."""
    return (bytes(8)+rules.crypt(bytes(0x140),0)).ljust(rules.STEP,b'\0')

class Game:
    """lives: what each read of the live records finds, the last one staying."""
    def __init__(self,lives,saved,box=b''):
        self.lives,self.saved,self.box,self.t=list(lives),saved,box,0
    def frame(self):
        self.t+=1
        return self.t
    def rd(self,a,n):
        if a==rules.HEAP+rules.LIVE:data=self.lives.pop(0) if len(self.lives)>1 else self.lives[0]
        else:data={rules.HEAP+rules.PARTY:self.saved,rules.HEAP+rules.BOXES:self.box}.get(a,b'')
        return data[:n].ljust(n,b'\0')

class Base(unittest.TestCase):
    balls=True  # Poké Balls have been handed out
    def keeper(self,game):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp=tmp.name
        k=rules.Keeper(game,Path(tmp.name))
        k.start(dict(run='x',on=True,turn=1,place=None))
        k.book.armed=self.balls or k.book.armed
        k.read_party()
        return k
    def names(self,k):return [m['name'] for m in k.party]
    def dead(self,k):return [f['name'] for f in k.book.fallen]
    def kinds(self,k):return [e['what'] for e in k.events]

class Demonstration(unittest.TestCase):
    def test_a_catch_that_is_not_known_as_ours_is_not_told(self):
        import inspect
        class Book:places={'Route 2':dict(species='Wooloo',end='caught'),'Route 1':dict(species='Rookidee',end='caught',ours=True),
                          'Route 3':dict(species='Nickit',end='fled')};fallen=[];team=None;own={}
        for name in('view','shown'):setattr(Book,name,getattr(nuzlocke.Ledger,name))
        self.assertEqual(Book().view()['places_used'],{'Route 1':'Rookidee (caught)','Route 3':'Nickit (fled)'})

class Story(Base):
    """late1 a, turn 703: Eternatus was caught with no HP, as the story has it, and was booked as lost at once."""
    def ours(self,k,hp,key='e'):
        number=next(i for i,n in enumerate(nuzlocke.wild()['species']) if n=='Eternatus')
        k.fresh=True
        k.ours(dict(key=key,number=number,name='Eternatus',hp=hp,max_hp=220,egg=False,met=0,level=60))
    def test_caught_with_no_hp_is_no_loss(self):
        live,saved=measured('loaded_two')
        k=self.keeper(Game([live],saved))
        for _ in range(3):self.ours(k,0)
        self.assertEqual(self.dead(k),[])
        self.ours(k,220)
        self.ours(k,0)
        self.assertEqual(self.dead(k),['Eternatus'])

class NewGame(Base):
    def check(self,name,who):
        live,saved=measured(name)
        k=self.keeper(Game([live],saved))
        self.assertTrue(k.live,k.events)
        self.assertEqual(self.names(k),who)
        self.assertNotIn('unsure',self.kinds(k))
        return k
    def test_one_loaded(self):self.check('loaded_one',['Ember'])
    def test_two_loaded(self):self.check('loaded_two',['Dash','Nutmeg'])
    def test_the_first_before_any_save(self):
        k=self.check('starter',['Dash'])
        self.assertEqual(k.saved,[])
        self.assertEqual((k.party[0]['hp'],k.party[0]['max_hp']),(21,21))
    def test_another_nobody_in_the_empty_places(self):self.check('weald',['Dash'])
    def test_a_faint_before_any_save_counts(self):
        live,saved=measured('starter')
        k=self.keeper(Game([put(live,0,hurt(slot(live,0),0))],saved))
        self.assertEqual(self.dead(k),['Dash'])
    def test_a_catch_appears(self):
        one,saved=measured('loaded_two')
        game=Game([put(one,1,slot(one,2))],saved)
        k=self.keeper(game)
        self.assertEqual(self.names(k),['Dash'])
        game.lives=[one]
        k.read_party()
        self.assertEqual(self.names(k),['Dash','Nutmeg'])
    def test_a_death_counts_although_another_record_cannot_be_read(self):
        live,saved=measured('loaded_two')
        torn=slot(live,0)[:20]+bytes(40)+slot(live,0)[60:]
        k=self.keeper(Game([put(put(live,0,torn),1,hurt(slot(live,1),0))],saved))
        self.assertFalse(k.live)
        self.assertEqual(self.dead(k),['Nutmeg'])
        self.assertIn('unsure',self.kinds(k))
        self.assertNotEqual(k.report()['book']['team'],'over')
    def test_a_list_lost_later_is_written_down(self):
        live,saved=measured('loaded_two')
        game=Game([live],saved)
        k=self.keeper(game)
        game.lives=[put(live,3,b'\x07'*rules.STEP)]
        k.read_party()
        self.assertEqual(self.names(k),['Dash','Nutmeg'])
        self.assertIn('unsure',self.kinds(k))

class BeforeTheFirstBall(Base):
    """The owner's rule (12-29): one that faints before the first Poke Ball is received is not lost."""
    balls=False
    def setUp(self):
        self.one,self.saved=measured('starter')
        self.down=put(self.one,0,hurt(slot(self.one,0),0))
    def turn(self,k,game,live):
        game.lives=[live]
        k.read_party()
        return k.report()['book']
    def start(self):
        game=Game([self.one],self.saved)
        k=self.keeper(game)
        k.book.own['Dash']='Scorbunny'
        return k,game
    def test_the_loss_to_hop(self):
        k,game=self.start()
        book=self.turn(k,game,self.down)
        k.book.page(1,100,['Dash fainted!'])
        self.assertEqual((self.dead(k),book['team'],k.book.dead()),([],None,set()))
        self.turn(k,game,self.one)
        self.assertEqual(k.living()[0]['name'],'Dash')
        self.assertFalse(k.lost(dict(name='Dash')))
    def test_the_same_after_the_ball(self):
        k,game=self.start()
        k.book.page(1,50,['A bit of pocket money for your journey.'])
        self.turn(k,game,self.down)
        self.assertEqual(self.dead(k),['Dash'])
    def test_still_down_when_the_ball_comes_and_after_a_restart(self):
        k,game=self.start()
        k.book.page(1,10,['Dash fainted!'])
        self.turn(k,game,self.down)
        k.book.page(1,500,['A bit of pocket money for your journey.'])
        self.assertEqual(self.turn(k,game,put(self.down,3,self.down[3*rules.STEP:4*rules.STEP]))['fallen'],[])
        again=rules.Keeper(Game([self.down],self.saved),Path(tempfile.mkdtemp(dir=self.tmp)))
        again.start(dict(run='x',on=True,turn=3,place=None,book=json.loads(json.dumps(dict(k.book.data(),more=dict(k.book.more,saved=1))))))
        again.read_party()
        self.assertEqual(self.dead(again),[])
    def test_it_stands_up_and_falls_again_with_balls(self):
        k,game=self.start()
        self.turn(k,game,self.down)
        k.book.page(1,500,['A bit of pocket money for your journey.'])
        self.turn(k,game,self.one)
        self.turn(k,game,self.down)
        self.assertEqual(self.dead(k),['Dash'])
    def test_the_words_alone_count_again_with_balls(self):
        k,game=self.start()
        self.turn(k,game,self.down)
        k.book.page(1,500,['A bit of pocket money for your journey.'])
        k.book.page(1,900,['Dash fainted!'])
        self.assertEqual(self.dead(k),['Dash'])
    def test_every_way_the_ball_shows_itself(self):
        for words in (['A bit of pocket money for your journey.'],['Your mum gave you those Poké Balls, did she?'],['You obtained 20 Poké Balls!'],
                      ['Poké Balls ×5 A device for catching wild Pokémon.'],['You used a Poké Ball.'],['Gotcha!','Skwovet was caught!']):
            k,game=self.start()
            self.assertFalse(k.book.balls(),words)
            k.book.page(1,50,words)
            self.assertTrue(k.book.balls(),words)
        k=self.start()[0]
        k.book.page(1,50,['A device for catching wild Pokémon. 200'])  # a shop's list owns nothing
        self.assertFalse(k.book.balls())
    def test_one_caught_in_the_wild_says_it_before_its_death_is_booked(self):
        live,saved=measured('loaded_two')
        k=self.keeper(Game([put(live,0,hurt(slot(live,0),0))],saved))
        self.assertTrue(k.book.armed)
        self.assertEqual(self.dead(k),['Dash'])
    def test_a_book_with_places_or_losses_is_past_it(self):
        for book in (dict(armed=True),dict(places={'Route 1':dict(species='Wooloo',end='caught')}),dict(fallen=[dict(name='Ace')])):
            b=nuzlocke.Ledger(tempfile.mkdtemp(),keep=False)
            b.take(book)
            self.assertTrue(b.armed)
    def test_a_return_to_a_save_from_before_the_ball(self):
        k,game=self.start()
        stamp=[1]
        k.book.save_stamp=lambda:stamp[0]
        k.book.page(1,50,['A bit of pocket money for your journey.'])
        k.book.restored()
        self.assertFalse(k.book.balls())
        k.book.page(1,50,['A bit of pocket money for your journey.'])
        stamp[0]=2  # saved since, so the loaded save has the balls
        k.book.restored()
        self.assertTrue(k.book.balls())

class End(Base):
    """'over' stops a lane's record for good."""
    def setUp(self):
        live,self.saved=measured('loaded_two')
        self.well=put(live,1,hurt(slot(live,1),0))                 # Dash can fight, Nutmeg has fainted
        for i in range(2,6):self.well=put(self.well,i,left_by_deposit())  # the empty places the old check knew as empty too
        self.wiped=put(self.well,0,hurt(slot(live,0),0))
        self.entry=self.saved[:rules.SIZE]                         # Dash as a Box would keep it
    def half(self):
        """Dash's record while it is written: the front still zeros, the numbers behind it there."""
        return put(self.well,0,bytes(0x148)+slot(self.well,0)[0x148:])
    def test_half_written_record_stays_that_way(self):
        game=Game([self.well],self.saved)
        k=self.keeper(game)
        game.lives=[self.half()]
        k.read_party()
        self.assertEqual(self.names(k),['Dash','Nutmeg'])
        self.assertIsNone(k.report()['book']['team'])
    def test_half_written_record_at_the_first_look(self):
        k=self.keeper(Game([self.half()],self.saved))
        self.assertNotEqual(k.report()['book']['team'],'over')
    def test_one_look_that_misses_the_healthy_one(self):
        gone=put(self.well,0,bytes(rules.STEP))
        for first in (True,False):
            game=Game([gone,self.well] if first else [self.well],self.saved)
            k=self.keeper(game)
            if not first:
                game.lives=[gone,self.well]
                k.read_party()
            self.assertNotEqual(k.report()['book']['team'],'over')
            k.read_party()
            self.assertEqual(self.names(k),['Dash','Nutmeg'])
    def test_a_real_wipe_ends_and_counts_each_once(self):
        game=Game([self.well],self.saved)
        k=self.keeper(game)
        game.lives=[self.wiped]
        for _ in range(3):
            k.read_party()
            self.assertEqual(k.report()['book']['team'],'over')
        self.assertEqual(sorted(self.dead(k)),['Dash','Nutmeg'])
    def test_a_wipe_of_a_game_standing_still_is_not_yet_the_end_but_loses_no_death(self):
        game=Game([self.wiped],self.saved)
        game.frame=lambda:7
        k=self.keeper(game)
        self.assertIsNone(k.report()['book']['team'])
        self.assertEqual(sorted(self.dead(k)),['Dash','Nutmeg'])
    def test_the_only_healthy_one_put_away(self):
        game=Game([self.well],self.saved)
        k=self.keeper(game)
        game.lives,game.box=[put(self.well,0,left_by_deposit())],self.entry
        k.read_party()
        self.assertEqual(self.names(k),['Nutmeg'])
        self.assertEqual(k.report()['book']['team'],'whiteout')
    def test_one_look_that_misses_the_healthy_one_in_the_box(self):
        live=put(put(self.well,0,left_by_deposit()),1,slot(self.wiped,1))
        game=Game([live],self.saved,self.entry)
        k=self.keeper(game)
        reads,rd=[],game.rd
        def late(a,n):
            if a==rules.HEAP+rules.BOXES:
                reads.append(n)
                if len(reads)==1:return bytes(n)
            return rd(a,n)
        game.rd=late
        self.assertNotEqual(k.report()['book']['team'],'over')
        self.assertEqual(k.report()['book']['team'],'whiteout')
    def test_the_saved_copy_and_a_damaged_list_never_end_a_run(self):
        # Review 1229b: only Dash saved and dead, Nutmeg alive, an unused place damaged.
        torn=put(put(self.wiped,1,slot(self.well,0)),3,b'\x07'*rules.STEP)
        dash=put(torn,0,slot(self.wiped,0))
        dash=put(dash,1,slot(measured('loaded_two')[0],1))
        k=self.keeper(Game([dash],self.saved[:rules.SIZE]))
        for _ in range(2):
            self.assertNotEqual(k.report()['book']['team'],'over')
        self.assertEqual(self.dead(k),['Dash'])
    def test_an_end_is_not_handed_on_to_a_turn_that_cannot_read(self):
        old=self.keeper(Game([self.wiped],self.saved)).report()['book']
        self.assertEqual(old['team'],'over')
        k=rules.Keeper(Game([bytes(LIVES)],b''),Path(tempfile.mkdtemp(dir=self.tmp)))
        k.start(dict(run='x',on=True,turn=2,place=None,book=json.loads(json.dumps(old))))
        k.read_party()
        self.assertIsNone(k.report()['book']['team'])
    def test_a_box_that_cannot_be_read_again_is_not_the_end(self):
        game=Game([self.wiped],self.saved)
        k=self.keeper(game)
        reads,rd=[],game.rd
        def once(a,n):
            if a==rules.HEAP+rules.BOXES:
                reads.append(n)
                if len(reads)>1:return b''
            return rd(a,n)
        game.rd=once
        self.assertNotEqual(k.report()['book']['team'],'over')
    def test_a_party_of_strangers_is_taken_when_it_reads_the_same_twice(self):
        live=put(measured('loaded_two')[0],0,bytes(rules.STEP))  # Nutmeg alone, the save knows only Dash
        k=self.keeper(Game([live],self.saved[:rules.SIZE]))
        self.assertTrue(k.live,k.events)
        self.assertEqual(self.names(k),['Nutmeg'])
    def test_one_look_at_strangers_is_not_enough(self):
        live=put(measured('loaded_two')[0],0,bytes(rules.STEP))
        k=self.keeper(Game([live,measured('loaded_two')[0]],self.saved[:rules.SIZE]))
        self.assertEqual(self.names(k),['Dash'])
    def test_one_faint_of_two_of_the_same_name_counts_once(self):
        a,b=(pack('Ace',815,15,h,30,born=n) for h,n in ((20,'first'),(0,'second')))
        jet=pack('Jet',815,15,20,30)
        row=lambda m:(m[:0x148].ljust(rules.STATS,b'\0')+m[0x148:]).ljust(rules.STEP,b'\0')
        live=(row(b)+row(jet)).ljust(LIVES,b'\0')
        game=Game([put(live,4,b'\x07'*rules.STEP)],a+jet)
        k=self.keeper(game)
        k.book.mons[rules.mon(b)['key']]=dict(name='Ace',species='Cinderace')  # ours from an earlier turn
        k.read_party()
        k.book.page(1,200,['Ace fainted!'])
        self.assertEqual([f['key'] for f in k.book.fallen],[rules.mon(b)['key']])
    def test_a_standing_game_is_waited_for_once(self):
        game=Game([self.wiped],self.saved)
        game.frame=lambda:7
        k=self.keeper(game)
        k.report()
        start=time.monotonic()
        for _ in range(10):
            k.read_party()
            self.assertIsNone(k.report()['book']['team'])
        self.assertLess(time.monotonic()-start,.6)
    def test_a_standing_game_costs_a_turn_less_than_0_6_s(self):
        game=Game([self.wiped],self.saved)
        game.frame=lambda:7
        start=time.monotonic()
        self.keeper(game).report()
        self.assertLess(time.monotonic()-start,.6)
    def test_a_wipe_with_healthy_ones_in_the_box(self):
        live=put(put(self.well,0,left_by_deposit()),1,slot(self.wiped,1))
        k=self.keeper(Game([live],self.saved,self.entry))
        self.assertEqual(k.report()['book']['team'],'whiteout')

if __name__=='__main__':unittest.main()
