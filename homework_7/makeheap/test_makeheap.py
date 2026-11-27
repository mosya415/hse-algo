"""Запуск из корня репозитория: python3 -m unittest homework_7.makeheap.test_makeheap"""

import unittest

from homework_7.makeheap.makeheap import makeheap, makeheap_n_log_n


class TestMakeheap(unittest.TestCase):
    def check(self, nums):
        for algorithm in (makeheap_n_log_n, makeheap):
            with self.subTest(algorithm=algorithm.__name__):
                arr = list(nums)
                self.assertIs(algorithm(arr), arr)
                self.assertCountEqual(arr, nums)
                for index in range(1, len(arr)):
                    self.assertLessEqual(arr[(index - 1) // 2], arr[index])

    def test_empty_array(self):
        self.check([])

    def test_single_element(self):
        self.check([5])

    def test_two_elements(self):
        self.check([2, 1])
        self.check([1, 2])

    def test_example_from_readme(self):
        self.check([9, 4, 7, 1, 3, 6, 2])

    def test_sorted_array(self):
        self.check(list(range(31)))

    def test_reversed_array(self):
        self.check(list(range(63, -1, -1)))

    def test_repeated_values(self):
        self.check([4, 2, 4, 1, 2, 4])
        self.check([3, 3, 3, 3])

    def test_negative_values_and_zero(self):
        self.check([0, -1, 5, -1, 3, 0])

    def test_last_parent_has_one_child(self):
        self.check([8, 6, 7, 4, 5, 1])


if __name__ == "__main__":
    unittest.main()
