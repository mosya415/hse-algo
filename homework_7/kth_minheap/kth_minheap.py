"""Задача 2. K-й наибольший элемент через minheap размера k."""

import heapq

from homework_7.makeheap.makeheap import makeheap, sift_down


def kth_largest(nums, k):
    """Версия на собственной minheap."""
    if k < 1 or k > len(nums):
        raise ValueError("k должно быть от 1 до длины массива")

    heap = nums[:k]
    makeheap(heap)
    for index in range(k, len(nums)):
        if nums[index] > heap[0]:
            heap[0] = nums[index]
            sift_down(heap, 0)
    return heap[0]


def kth_largest_heapq(nums, k):
    """Версия с heapq."""
    if k < 1 or k > len(nums):
        raise ValueError("k должно быть от 1 до длины массива")

    heap = nums[:k]
    heapq.heapify(heap)
    for index in range(k, len(nums)):
        if nums[index] > heap[0]:
            heapq.heapreplace(heap, nums[index])
    return heap[0]


if __name__ == "__main__":
    nums = [int(value) for value in input().split()]
    k = int(input())
    print("Своя куча:", kth_largest(nums, k))
    print("heapq:", kth_largest_heapq(nums, k))
