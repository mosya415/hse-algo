"""Задача 3. Сортировка кучей на месте, по возрастанию."""


def _sift_down_max(arr, index, size):
    while 2 * index + 1 < size:
        child = 2 * index + 1
        if child + 1 < size and arr[child + 1] > arr[child]:
            child += 1
        if arr[index] >= arr[child]:
            break
        arr[index], arr[child] = arr[child], arr[index]
        index = child


def heapsort(arr):
    size = len(arr)
    for index in range(size // 2 - 1, -1, -1):
        _sift_down_max(arr, index, size)

    for end in range(size - 1, 0, -1):
        # Максимум уходит в конец, отсортированный хвост дальше не трогаем.
        arr[0], arr[end] = arr[end], arr[0]
        _sift_down_max(arr, 0, end)
    return arr


if __name__ == "__main__":
    nums = [int(value) for value in input().split()]
    print(heapsort(nums))
