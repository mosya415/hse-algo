"""Задача 3. K-й наибольший элемент без сортировки массива."""

from random import randrange


def kth_largest(nums, k):
    if k < 1 or k > len(nums):
        raise ValueError("k должно быть от 1 до длины массива")

    values = list(nums)
    target = len(values) - k
    left, right = 0, len(values) - 1

    while left < right:
        pivot = values[randrange(left, right + 1)]
        less, index, greater = left, left, right

        # Слева значения меньше pivot, справа больше, между ними равные.
        while index <= greater:
            if values[index] < pivot:
                values[less], values[index] = values[index], values[less]
                less += 1
                index += 1
            elif values[index] > pivot:
                values[index], values[greater] = values[greater], values[index]
                greater -= 1
            else:
                index += 1

        if target < less:
            right = less - 1
        elif target > greater:
            left = greater + 1
        else:
            return values[target]

    return values[left]


if __name__ == "__main__":
    nums = [int(value) for value in input().split()]
    k = int(input())
    print(kth_largest(nums, k))
