"""Задача 2. Сортировки слиянием и быстрая сортировка без рекурсии."""

from compare.compare import _merge, _partition


def merge_sort_iterative(nums):
    values = list(nums)
    size = len(values)
    buffer = [None] * size
    width = 1

    while width < size:
        for left in range(0, size, 2 * width):
            middle = min(left + width, size)
            right = min(left + 2 * width, size)
            _merge(values, buffer, left, middle, right)
        width *= 2

    return values


def quick_sort_iterative(nums):
    values = list(nums)
    stack = [(0, len(values) - 1)]

    while stack:
        left, right = stack.pop()
        if left >= right:
            continue
        pivot = _partition(values, left, right)

        # Больший отрезок кладём первым, чтобы меньший обрабатывался сразу.
        if pivot - left >= right - pivot:
            stack.append((left, pivot - 1))
            stack.append((pivot + 1, right))
        else:
            stack.append((pivot + 1, right))
            stack.append((left, pivot - 1))

    return values


if __name__ == "__main__":
    nums = [int(value) for value in input().split()]
    print("mergesort:", merge_sort_iterative(nums))
    print("quicksort:", quick_sort_iterative(nums))
