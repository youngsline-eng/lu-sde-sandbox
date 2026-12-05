import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from synthetic.mathx import multiply


class TestMultiply(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_zero(self):
        self.assertEqual(multiply(0, 5), 0)

    def test_negative(self):
        self.assertEqual(multiply(-2, 6), -12)

    def test_floats(self):
        self.assertAlmostEqual(multiply(0.5, 4), 2.0)


if __name__ == "__main__":
    unittest.main()
