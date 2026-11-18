"""Запуск из homework_6: python3 -m unittest iterative.test_iterative"""

import unittest

from iterative.iterative import merge_sort_iterative, quick_sort_iterative


class TestIterativeSorts(unittest.TestCase):
    def check(self, nums, expected):
        for algorithm in (merge_sort_iterative, quick_sort_iterative):
            with self.subTest(algorithm=algorithm.__name__):
                self.assertEqual(algorithm(nums), expected)

    def test_empty_array(self):
        self.check([], [])

    def test_single_element(self):
        self.check([7], [7])

    def test_two_elements(self):
        self.check([2, 1], [1, 2])
        self.check([1, 2], [1, 2])

    def test_sorted_array(self):
        self.check([1, 2, 3, 4, 5], [1, 2, 3, 4, 5])

    def test_reversed_array(self):
        self.check([5, 4, 3, 2, 1], [1, 2, 3, 4, 5])

    def test_repeated_values(self):
        self.check([4, 2, 4, 1, 2, 4], [1, 2, 2, 4, 4, 4])
        self.check([3, 3, 3, 3], [3, 3, 3, 3])

    def test_negative_values_and_zero(self):
        self.check([0, -1, 5, -1, 3, 0], [-1, -1, 0, 0, 3, 5])

    def test_incomplete_last_block(self):
        self.check([9, 2, 8, 1, 7], [1, 2, 7, 8, 9])
        self.check([4, 0, 5, 2, 3, 1], [0, 1, 2, 3, 4, 5])

    def test_example_from_readme(self):
        self.check([8, 3, 7, 4, 9, 2, 6], [2, 3, 4, 6, 7, 8, 9])

    def test_long_sorted_array(self):
        nums = list(range(1500))
        self.check(nums, nums)
        self.check(nums[::-1], nums)


if __name__ == "__main__":
    unittest.main()
