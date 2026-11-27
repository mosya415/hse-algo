"""Задача 1. Два способа построить minheap на месте."""


def sift_up(heap, index):
    while index > 0:
        parent = (index - 1) // 2
        if heap[parent] <= heap[index]:
            break
        heap[parent], heap[index] = heap[index], heap[parent]
        index = parent


def sift_down(heap, index):
    size = len(heap)
    while 2 * index + 1 < size:
        child = 2 * index + 1
        if child + 1 < size and heap[child + 1] < heap[child]:
            child += 1
        if heap[index] <= heap[child]:
            break
        heap[index], heap[child] = heap[child], heap[index]
        index = child


def makeheap_n_log_n(arr):
    for index in range(1, len(arr)):
        sift_up(arr, index)
    return arr


def makeheap(arr):
    # Листья уже являются кучами. Начинаем с последнего родителя.
    for index in range(len(arr) // 2 - 1, -1, -1):
        sift_down(arr, index)
    return arr


if __name__ == "__main__":
    nums = [int(value) for value in input().split()]
    print("makeheap_n_log_n:", makeheap_n_log_n(nums.copy()))
    print("makeheap:", makeheap(nums.copy()))
