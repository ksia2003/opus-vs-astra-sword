import json,os,subprocess,time,unittest
from unittest.mock import patch
import daily,lane

class LightProbe(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(os.environ,SWORD_LANE='b',SWORD_SAVE='trial-b'))
        self.pc=self.enterContext(patch.object(daily,'pc'))
        self.ps=self.enterContext(patch.object(daily,'day',return_value='{"fallback":true}'))
        self.info=dict(path=lane.EXE,save='trial-b',pid=5,born='123',watcher=55,at=time.time(),savedAt=20,
                       free=2,room=70,ram=3,disk=120,gpu=9,busy=True,quiet=False,frame=1500)
    def read(self,**kw):
        self.pc.return_value=json.dumps(dict(self.info,**kw))
        return daily.probe()
    def test_one_cat(self):
        out=self.read()
        self.assertEqual(out['sample'],self.info)
        self.assertTrue(out['busy'] and out['saved'] and out['game'] and out['watch'])
        self.pc.assert_called_once_with('cat','/mnt/d/swsh/lane-b/day.json',timeout=5)
        self.ps.assert_not_called()
    def test_only_if_stale(self):
        self.read(at=time.time()-14)
        self.ps.assert_not_called()
        self.assertTrue(self.read(at=time.time()-16)['fallback'])
        self.ps.assert_called_once_with('probe')
    def test_no_file_startup(self):
        self.pc.side_effect=subprocess.CalledProcessError(1,'cat',stderr='No such file or directory')
        self.assertTrue(daily.probe()['fallback'])
    def test_refuse_wrong_identity(self):
        for fields in (dict(path='wrong'),dict(save='trial-a'),dict(born=''),dict(pid=0)):
            with self.assertRaises((ValueError,RuntimeError)):self.read(**fields)
        self.ps.assert_not_called()
    def test_link_failure_no_fork(self):
        self.pc.side_effect=subprocess.TimeoutExpired('cat',5)
        with self.assertRaises(subprocess.TimeoutExpired):daily.probe()
        self.ps.assert_not_called()
