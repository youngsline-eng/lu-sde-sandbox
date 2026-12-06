import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from synthetic.task_progress import task_progress


class TaskProgressTests(unittest.TestCase):
    def test_zero_total(self):
        self.assertEqual(
            task_progress(0, 0),
            {"total": 0, "completed": 0, "remaining": 0, "percent": 0.0},
        )

    def test_partial(self):
        self.assertEqual(
            task_progress(4, 1),
            {"total": 4, "completed": 1, "remaining": 3, "percent": 25.0},
        )

    def test_full(self):
        r = task_progress(7, 7)
        self.assertEqual(r["remaining"], 0)
        self.assertEqual(r["percent"], 100.0)

    def test_none_completed(self):
        self.assertEqual(task_progress(5, 0)["percent"], 0.0)

    def test_rounding(self):
        self.assertEqual(task_progress(3, 1)["percent"], 33.33)
        self.assertEqual(task_progress(3, 2)["percent"], 66.67)

    def test_percent_is_float(self):
        self.assertIsInstance(task_progress(2, 1)["percent"], float)
        self.assertIsInstance(task_progress(0, 0)["percent"], float)

    def test_negative_values(self):
        with self.assertRaises(ValueError):
            task_progress(-1, 0)
        with self.assertRaises(ValueError):
            task_progress(5, -1)

    def test_completed_exceeds_total(self):
        with self.assertRaises(ValueError):
            task_progress(2, 3)

    def test_non_int(self):
        for args in [(1.0, 0), (5, 1.5), ("5", 1), (None, 0), (5, None)]:
            with self.subTest(args=args):
                with self.assertRaises(TypeError):
                    task_progress(*args)

    def test_bool(self):
        with self.assertRaises(TypeError):
            task_progress(True, 0)
        with self.assertRaises(TypeError):
            task_progress(5, False)


if __name__ == "__main__":
    unittest.main()
