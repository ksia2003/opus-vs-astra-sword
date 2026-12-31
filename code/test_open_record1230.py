"""A party record the game has open for a moment is no word about the one it belongs to (clean3, 12-30 05:02: Dash booked as lost while
a map loaded; caught again on both running games the same morning)."""
import struct,unittest
import rules
from test_party1229 import Base,Game,MEASURED,measured,slot,put,hurt

def opened(record,ordered):
    """The same record with its cipher off: the blocks still as they lie, or already in order."""
    constant=struct.unpack_from('<I',record)[0]
    body=rules.crypt(record[8:0x148],constant)
    if ordered:
        order=rules.ORDER[(constant>>13&31)%24]
        body=b''.join(body[80*order.index(c):80*order.index(c)+80] for c in 'ABCD')
    stats=rules.STATS
    return record[:8]+body+record[0x148:stats]+rules.crypt(record[stats:stats+16],constant)+record[stats+16:]

class Open(Base):
    def rows(self):
        for name in MEASURED:
            live,saved=measured(name)
            for i in range(6):
                if rules.playing(slot(live,i)):yield name,i,live,saved
    def test_not_read_as_anybody(self):
        n=0
        for name,i,live,saved in self.rows():
            for ordered in (False,True):
                self.assertIsNone(rules.playing(opened(slot(live,i),ordered)),(name,i,ordered));n+=1
        self.assertGreater(n,8)
    def test_seen_once_or_staying_nobody_is_lost(self):
        for name,i,live,saved in self.rows():
            for ordered in (False,True):
                bad=put(live,i,opened(slot(live,i),ordered))
                for reads in ([live,bad,live],[live,bad],[bad,live],[bad]):
                    k=self.keeper(Game(reads,saved))
                    for _ in range(4):k.raw=None;k.read_party()
                    self.assertEqual([f for f in k.book.fallen],[],(name,i,ordered,len(reads)))
                    self.assertNotIn('',[m['name'] for m in k.book.mons.values()])
    def test_a_real_faint_still_counts(self):
        for name,i,live,saved in self.rows():
            down=put(live,i,hurt(slot(live,i),0))
            k=self.keeper(Game([live,down],saved))
            for _ in range(3):k.raw=None;k.read_party()
            self.assertEqual(len(k.book.fallen),1,(name,i))

if __name__=='__main__':unittest.main()
