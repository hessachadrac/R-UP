import unittest
from attenuation import metrics
import math

class TestMetrics(unittest.TestCase):
    def test_half(self):
        r = metrics(1, math.log(2), 1, 1)
        self.assertAlmostEqual(r['HVL_cm'], 1)
        self.assertAlmostEqual(r['RPE_percent'], 50)
    def test_zero(self):
        self.assertEqual(metrics(1, 1, 1, 0)['RPE_percent'], 0)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            metrics(1, -1, 1, 1)

if __name__ == '__main__':
    unittest.main()
