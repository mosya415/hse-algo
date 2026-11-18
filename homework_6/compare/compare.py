"""Задача 1. Рекурсивные сортировки и замер времени."""

from functools import wraps
from time import perf_counter


def timer(func):
    """Вернуть результат функции и время её выполнения в секундах."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = func(*args, **kwargs)
        return result, perf_counter() - start

    return wrapper


def _merge(values, buffer, left, middle, right):
    i, j, write = left, middle, left
    while i < middle and j < right:
        if values[i] <= values[j]:
            buffer[write] = values[i]
            i += 1
        else:
            buffer[write] = values[j]
            j += 1
        write += 1

    while i < middle:
        buffer[write] = values[i]
        i += 1
        write += 1
    while j < right:
        buffer[write] = values[j]
        j += 1
        write += 1

    values[left:right] = buffer[left:right]


def merge_sort(nums):
    values = list(nums)
    buffer = [None] * len(values)

    def sort(left, right):
        if right - left <= 1:
            return
        middle = (left + right) // 2
        sort(left, middle)
        sort(middle, right)
        _merge(values, buffer, left, middle, right)

    sort(0, len(values))
    return values


def _partition(values, left, right):
    pivot = values[right]
    boundary = left
    for index in range(left, right):
        if values[index] < pivot:
            values[boundary], values[index] = values[index], values[boundary]
            boundary += 1
    values[boundary], values[right] = values[right], values[boundary]
    return boundary


def quick_sort(nums):
    values = list(nums)

    def sort(left, right):
        while left < right:
            pivot = _partition(values, left, right)
            # Рекурсивно сортируем меньшую часть, большую продолжаем в цикле.
            if pivot - left < right - pivot:
                sort(left, pivot - 1)
                left = pivot + 1
            else:
                sort(pivot + 1, right)
                right = pivot - 1

    sort(0, len(values) - 1)
    return values


if __name__ == "__main__":
    nums = [int(value) for value in input().split()]
    for algorithm in (merge_sort, quick_sort):
        result, seconds = timer(algorithm)(nums)
        print(f"{algorithm.__name__}: {result}, {seconds:.6f} с")
