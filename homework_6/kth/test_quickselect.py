"""Запуск из homework_6: python3 -m unittest kth.test_quickselect"""

import unittest
from unittest.mock import call, patch

from kth.quickselect import kth_largest


class TestKthLargest(unittest.TestCase):
    def test_examples_from_statement(self):
        self.assertEqual(kth_largest([3, 2, 1, 5, 6, 4], 2), 5)
        self.assertEqual(kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4)

    def test_single_element(self):
        self.assertEqual(kth_largest([8], 1), 8)

    def test_largest_and_smallest(self):
        nums = [8, 2, 6, 1, 9]
        self.assertEqual(kth_largest(nums, 1), 9)
        self.assertEqual(kth_largest(nums, len(nums)), 1)

    def test_every_rank_with_duplicates(self):
        nums = [4, 1, 4, -2, 9]
        for k, expected in enumerate([9, 4, 4, 1, -2], start=1):
            with self.subTest(k=k):
                self.assertEqual(kth_largest(nums, k), expected)

    def test_all_values_equal(self):
        self.assertEqual(kth_largest([5, 5, 5, 5], 3), 5)

    def test_negative_values_and_zero(self):
        self.assertEqual(kth_largest([-9, 0, -1, 7, -9], 3), -1)

    def test_sorted_and_reversed_arrays(self):
        self.assertEqual(kth_largest([1, 2, 3, 4, 5], 2), 4)
        self.assertEqual(kth_largest([5, 4, 3, 2, 1], 4), 2)

    def test_example_from_readme(self):
        # Фиксируем опорные элементы 5 и 8, чтобы повторить шаги из разбора.
        with patch("kth.quickselect.randrange", side_effect=[2, 7]) as choose:
            self.assertEqual(kth_largest([8, 2, 5, 2, 9, 7, 5, 1], 3), 7)
        self.assertEqual(choose.call_args_list, [call(0, 8), call(5, 8)])

    def test_invalid_k(self):
        for nums, k in (([], 1), ([1, 2], 0), ([1, 2], -1), ([1, 2], 3)):
            with self.subTest(nums=nums, k=k):
                with self.assertRaises(ValueError):
                    kth_largest(nums, k)


if __name__ == "__main__":
    unittest.main()
