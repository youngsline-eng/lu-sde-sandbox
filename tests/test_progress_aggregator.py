import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from synthetic.progress_aggregator import aggregate_progress


class AggregateProgressTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(
            aggregate_progress([]),
            {"task_count": 0, "completed_task_count": 0, "total": 0,
             "completed": 0, "remaining": 0, "percent": 0.0},
        )

    def test_all_zero_totals(self):
        r = aggregate_progress([(0, 0), (0, 0)])
        self.assertEqual(r["task_count"], 2)
        self.assertEqual(r["completed_task_count"], 0)
        self.assertEqual(r["percent"], 0.0)

    def test_weighted_not_averaged(self):
        r = aggregate_progress([(1, 1), (99, 0)])
        self.assertEqual(r["percent"], 1.0)  # average would be 50.0

    def test_mixed_completion(self):
        r = aggregate_progress([(4, 4), (4, 2), (0, 0)])
        self.assertEqual(r["task_count"], 3)
        self.assertEqual(r["completed_task_count"], 1)
        self.assertEqual(r["total"], 8)
        self.assertEqual(r["completed"], 6)
        self.assertEqual(r["remaining"], 2)
        self.assertEqual(r["percent"], 75.0)

    def test_all_completed(self):
        r = aggregate_progress([(3, 3), (5, 5)])
        self.assertEqual(r["completed_task_count"], 2)
        self.assertEqual(r["percent"], 100.0)
        self.assertEqual(r["remaining"], 0)

    def test_partial_rounding(self):
        self.assertEqual(aggregate_progress([(3, 1)])["percent"], 33.33)
        self.assertEqual(aggregate_progress([(3, 2)])["percent"], 66.67)

    def test_generator_input(self):
        r = aggregate_progress((t, t // 2) for t in (2, 4, 6))
        self.assertEqual(r["task_count"], 3)
        self.assertEqual(r["completed"], 6)
        self.assertEqual(r["percent"], 50.0)

    def test_bool_rejected(self):
        with self.assertRaises(TypeError):
            aggregate_progress([(True, 1)])
        with self.assertRaises(TypeError):
            aggregate_progress([(2, False)])

    def test_non_int_rejected(self):
        with self.assertRaises(TypeError):
            aggregate_progress([(2.0, 1)])

    def test_over_completion_rejected(self):
        with self.assertRaises(ValueError):
            aggregate_progress([(2, 1), (2, 3)])

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            aggregate_progress([(-1, 0)])


if __name__ == "__main__":
    unittest.main()
