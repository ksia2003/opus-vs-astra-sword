import unittest
from unittest.mock import patch
import onair
class Gate(unittest.TestCase):
    def test_who_may_start(self):
        ok=lambda *a:onair.allowed(*a) is None
        self.assertTrue(ok('private',onair.TEST,'Gen8 Live',False))
        self.assertTrue(ok('public',onair.REAL,'Gen8 Live',False))
        for a in (('private',onair.REAL,'Gen8 Live',False),('public',onair.TEST,'Gen8 Live',False),('private',onair.TEST,'Gen7 Live',False),
                  ('private',onair.TEST,'Gen8 Live',True),('unlisted',onair.TEST,'Gen8 Live',False)):self.assertFalse(ok(*a),a)
    def test_both_outputs_are_stopped_by_name(self):
        on,asked=dict(main=True,second=True),[]
        def ask(kind,**d):
            asked.append(kind)
            if kind=='StopStream':on['main']=False
            if kind=='StopOutput':on['second']=False;self.assertEqual(d['outputName'],'multi-output')
        with patch.object(onair,'ask',ask),patch.object(onair,'outputs',lambda:(on['main'],on['second'])),patch.object(onair.time,'sleep'):self.assertTrue(onair.off())
        self.assertEqual(asked,['StopStream','StopOutput'])
