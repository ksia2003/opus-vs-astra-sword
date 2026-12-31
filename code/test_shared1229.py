import json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from shared_tools import SharedDesk
from workshop import edits,put

# start3/tools.json, smallest recorded conflicting hunk and later insertion point.
OLD='            if question and self.quick:break\n'
BASE={'host.py':'def advance(self):\n        while True:\n'+OLD+'            return\n',
      'safety.py':'def choices(s):\n    return False\n'}
NEW={**BASE,'host.py':BASE['host.py'].replace(OLD,OLD.replace('quick','quick and not self.protect'))}
BAD=[['host.py',OLD,'']]
GOOD=[['safety.py','def choices(s):\n','def quantity(s):return None\ndef choices(s):\n']]

class Sync(unittest.TestCase):
    def install(self,d,i,change,trial=False):
        job=str(i)+('-2' if i==1 else '-1')
        d.items[str(i)]=dict(id=i,job=job,status='done',created=0,notice=False,answer='',turn=1)
        c=dict(id=i,job=job,turn=1,known=[],patch=change,source=edits(d.source,change))
        if trial:c.update(clean=1,last_checked=1)
        d.changes.append(c)
        d.persist()

    def pair(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        a,b=[SharedDesk(Path(tmp.name)/k,BASE) for k in 'ab']
        self.install(a,1,BAD)
        self.install(a,2,GOOD)
        a.publish()
        b.boundary(8)
        return a,b

    def test_restart_orders(self):
        for first in (0,1):
            with self.subTest(first=first),patch('workshop.snapshot',return_value=NEW):
                lanes=self.pair()
                d,peer=lanes[first],lanes[1-first]
                put(d.issue,dict(key='a/1-2',error='ValueError'))
                d=SharedDesk(d.folder)
                d.refresh(NEW)
                d.boundary(9)
                self.assertFalse(d.issue.exists())
                self.assertEqual([r['key'] for r in json.loads(d.shared.read_text())['rows']],['a/2-1'])
                # A new edit that cannot run on the old base must survive a stale peer.
                self.install(d,3,[['host.py','quick and not self.protect','quick and self.protect']])
                d.changes[-1].update(clean=5,last_checked=10)
                d.boundary(10)
                peer.boundary(10)
                self.assertEqual(peer.source,d.source)
                peer=SharedDesk(peer.folder)
                peer.refresh(NEW)
                peer.boundary(11)
                d.boundary(12)
                self.assertEqual(peer.source,d.source)
                self.assertEqual(len(d.changes),2)
                self.assertFalse(peer.issue.exists())
                owner=peer if first else d
                self.assertIn('The updated tools no longer fit this change',owner.items['1']['answer'])
                self.assertTrue(owner.items['1']['notice'])

    def test_legacy_with_pending_trial(self):
        a,b=self.pair()
        put(a.shared,dict(rows=json.loads(a.shared.read_text())['rows']))
        self.install(a,3,[['host.py','','local = True']],True)
        a.refresh(NEW)
        put(a.issue,dict(key='a/1-2',error='ValueError'))
        a.boundary(9)
        self.assertFalse(a.issue.exists())
        self.assertEqual([a.key(c) for c in a.changes],['a/2-1','a/3-1'])
        self.assertEqual(len(json.loads(a.shared.read_text())['rows']),1)

    def test_already_merged(self):
        a,b=self.pair()
        a.refresh(edits(BASE,GOOD))
        a.boundary(9)
        self.assertEqual([r['key'] for r in json.loads(a.shared.read_text())['rows']],['a/1-2'])
        self.assertEqual(a.source['safety.py'].count('def quantity'),1)

    def test_fitting_replacement_also_seen_elsewhere(self):
        a,b=self.pair()
        self.install(a,3,[['safety.py','return False','return None']])
        a.publish()
        b.boundary(10)
        self.assertEqual(b.source,a.source)
        self.assertEqual(len(b.changes),3)

    def test_snapshot_unavailable_then_recovers(self):
        a,b=self.pair()
        a.refresh(NEW)
        a.boundary(9)
        with patch('workshop.snapshot',side_effect=FileNotFoundError):
            b.boundary(9)
        self.assertEqual(len(json.loads(a.shared.read_text())['rows']),1)
        with patch('workshop.snapshot',return_value=NEW):
            b.boundary(10)
        self.assertFalse(b.issue.exists())
        self.assertEqual(b.source,a.source)

    def test_torn_history_is_never_published(self):
        a,b=self.pair()
        saved=a.shared.read_text()
        a.shared.write_text('{"rows":')
        b.boundary(10)
        self.assertEqual(a.shared.read_text(),'{"rows":')
        a.shared.write_text(saved)
        b.boundary(11)
        self.assertFalse(b.issue.exists())
        self.assertEqual(a.source,b.source)
