"""Сравнение heapsort, sorted и mergesort из домашнего задания 6."""

from random import Random
from statistics import median
from time import perf_counter

from homework_6.compare.compare import merge_sort
from homework_7.heapsort.heapsort import heapsort


def benchmark(sizes=(2000, 10000, 50000), repeats=3):
    rows = []
    for size in sizes:
        shuffled = list(range(size))
        Random(42).shuffle(shuffled)
        cases = (
            ("Случайный", shuffled),
            ("По возрастанию", list(range(size))),
            ("По убыванию", list(range(size - 1, -1, -1))),
        )

        for name, source in cases:
            expected = sorted(source)
            measurements = []
            for algorithm in (heapsort, sorted, merge_sort):
                times = []
                for _ in range(repeats):
                    values = source.copy()
                    start = perf_counter()
                    result = algorithm(values)
                    seconds = perf_counter() - start
                    if result != expected:
                        raise AssertionError(f"Ошибка в {algorithm.__name__}")
                    times.append(seconds)
                measurements.append(median(times))
            rows.append((size, name, *measurements))
    return rows


if __name__ == "__main__":
    print("3 повтора, медиана. Время в миллисекундах.")
    print(f"{'n':>6} {'Массив':<16} {'heapsort':>12} {'sorted':>12} {'mergesort':>12}")
    for size, name, heap_time, builtin_time, merge_time in benchmark():
        print(f"{size:>6} {name:<16} {heap_time * 1000:>12.3f} "
              f"{builtin_time * 1000:>12.3f} {merge_time * 1000:>12.3f}")
