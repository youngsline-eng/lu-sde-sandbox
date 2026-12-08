import unittest

from synthetic.u4b_interval_merge import merge_intervals


class MergeIntervalsTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(merge_intervals([]), [])

    def test_single(self):
        self.assertEqual(merge_intervals([(1, 2)]), [(1, 2)])

    def test_overlap(self):
        self.assertEqual(merge_intervals([(1, 4), (2, 6)]), [(1, 6)])

    def test_nested(self):
        self.assertEqual(merge_intervals([(1, 10), (2, 3)]), [(1, 10)])

    def test_touching(self):
        self.assertEqual(merge_intervals([(1, 3), (3, 5)]), [(1, 5)])

    def test_disjoint_unsorted(self):
        self.assertEqual(
            merge_intervals([(8, 9), (1, 2), (4, 5)]), [(1, 2), (4, 5), (8, 9)]
        )

    def test_input_not_mutated(self):
        data = [(5, 6), (1, 5)]
        merge_intervals(data)
        self.assertEqual(data, [(5, 6), (1, 5)])

    def test_invalid(self):
        for bad in ([(3, 1)], [(1.0, 2)], [(True, 2)], [(1, 2, 3)], [(1,)], [5]):
            with self.assertRaises(ValueError, msg=repr(bad)):
                merge_intervals(bad)


if __name__ == "__main__":
    unittest.main()
