"""Запуск из корня репозитория: python3 -m unittest homework_7.heapsort.test_heapsort"""

import unittest

from homework_7.heapsort.heapsort import heapsort


class TestHeapsort(unittest.TestCase):
    def check(self, nums, expected):
        arr = list(nums)
        self.assertIs(heapsort(arr), arr)
        self.assertEqual(arr, expected)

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
        self.check([4, 10, 3, 5, 1, 8, 2], [1, 2, 3, 4, 5, 8, 10])

    def test_last_parent_has_one_child(self):
        self.check([8, 6, 7, 4, 5, 1], [1, 4, 5, 6, 7, 8])


if __name__ == "__main__":
    unittest.main()
