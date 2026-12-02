import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import email_classifier as m
class T(unittest.TestCase):
    def test_billing(self):
        self.assertEqual(m.classify("I need a refund on the invoice")["label"], "billing")
    def test_tie(self):
        with self.assertRaises(ValueError):
            m.classify("refund this crash")
    def test_empty(self):
        with self.assertRaises(ValueError):
            m.classify(" ... ")
