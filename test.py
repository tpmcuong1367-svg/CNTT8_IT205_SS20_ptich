import unittest
from main import calculate_actual_pay

class TestPayroll(unittest.TestCase):
    def test_active_pay(self):
        player = {"salary": 5000, "status": "Active"}
        self.assertEqual(calculate_actual_pay(player), 5000)

    def test_benched_pay(self):
        player = {"salary": 6000, "status": "Benched"}
        self.assertEqual(calculate_actual_pay(player), 3000)