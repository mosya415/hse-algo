"""Запуск из корня репозитория: python3 -m unittest homework_7.kth_minheap.test_kth_minheap"""

import unittest

from homework_7.kth_minheap.kth_minheap import kth_largest, kth_largest_heapq


class TestKthMinheap(unittest.TestCase):
    def check(self, nums, k, expected):
        for algorithm in (kth_largest, kth_largest_heapq):
            with self.subTest(algorithm=algorithm.__name__, k=k):
                self.assertEqual(algorithm(nums, k), expected)

    def test_examples_from_statement(self):
        self.check([3, 2, 1, 5, 6, 4], 2, 5)
        self.check([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4)

    def test_single_element(self):
        self.check([8], 1, 8)

    def test_largest_and_smallest(self):
        self.check([8, 2, 6, 1, 9], 1, 9)
        self.check([8, 2, 6, 1, 9], 5, 1)

    def test_every_rank_with_duplicates(self):
        for k, expected in enumerate([9, 7, 7, 0, -2], start=1):
            self.check([7, -2, 7, 0, 9], k, expected)

    def test_all_values_equal(self):
        self.check([5, 5, 5, 5], 3, 5)

    def test_negative_values_and_zero(self):
        self.check([-9, 0, -1, 7, -9], 3, -1)

    def test_sorted_and_reversed_arrays(self):
        self.check([1, 2, 3, 4, 5], 2, 4)
        self.check([5, 4, 3, 2, 1], 4, 2)

    def test_largest_values_at_the_start(self):
        self.check([9, 8, 7, 1, 2, 3], 3, 7)

    def test_largest_values_at_the_end(self):
        self.check([1, 2, 3, 9, 8, 7], 3, 7)

    def test_example_from_readme(self):
        self.check([9, 2, 7, 4, 10, 6, 8], 3, 8)

    def test_invalid_k(self):
        for algorithm in (kth_largest, kth_largest_heapq):
            for nums, k in (([], 1), ([1, 2], 0), ([1, 2], -1), ([1, 2], 3)):
                with self.subTest(algorithm=algorithm.__name__, nums=nums, k=k):
                    with self.assertRaises(ValueError):
                        algorithm(nums, k)


if __name__ == "__main__":
    unittest.main()
