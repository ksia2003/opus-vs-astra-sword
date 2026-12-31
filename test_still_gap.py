import unittest
from unittest.mock import patch
import evidence

class StillTest(unittest.TestCase):
    def check(self, frames):
        with patch.object(evidence,'recent',side_effect=[[],frames]):
            return evidence.diagnostics(0)['still']

    def test_capture_gap(self):
        self.assertEqual(self.check([[0,582,290,2],[25.163,584,291,20]]),0)
        self.assertEqual(self.check([[0,582,290,0],[25.163,584,291,0]]),0)

    def test_true_still(self):
        self.assertEqual(self.check([[i/10,i*2,i,0] for i in range(211)]),21)
