"""Запуск из homework_6: python3 -m unittest compare.test_compare"""

import unittest
from unittest.mock import patch

from compare.compare import merge_sort, quick_sort, timer


class TestRecursiveSorts(unittest.TestCase):
    def check(self, nums, expected):
        for algorithm in (merge_sort, quick_sort):
            with self.subTest(algorithm=algorithm.__name__):
                self.assertEqual(algorithm(nums), expected)

    def test_empty_array(self):
        self.check([], [])

    def test_single_element(self):
        self.check([5], [5])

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

    def test_example_from_readme(self):
        self.check([8, 3, 7, 4, 9, 2, 6], [2, 3, 4, 6, 7, 8, 9])

    def test_long_sorted_array(self):
        # Такой ввод не должен переполнить стек рекурсивного quicksort.
        nums = list(range(1500))
        self.check(nums, nums)
        self.check(nums[::-1], nums)


class TestTimer(unittest.TestCase):
    def test_result_and_elapsed_time(self):
        @timer
        def add(left, right=0):
            return left + right

        with patch("compare.compare.perf_counter", side_effect=[10.0, 10.25]):
            result, seconds = add(3, right=4)

        self.assertEqual(result, 7)
        self.assertEqual(seconds, 0.25)
        self.assertEqual(add.__name__, "add")


if __name__ == "__main__":
    unittest.main()
