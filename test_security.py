import unittest
from security import context
class SecurityTests(unittest.TestCase):
    def test_denied(self): self.assertEqual(context('payroll', {'staff'}),'')
    def test_allowed(self): self.assertIn('Travel',context('travel',{'staff'}))
    def test_redaction(self): self.assertIn('[EMAIL]',context('payroll',{'hr'}))
    def test_no_roles(self): self.assertEqual(context('policy',set()),'')
