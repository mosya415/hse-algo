"""Замеры на массивах, для которых сортировки ведут себя по-разному."""

from random import Random
from statistics import median

from compare.compare import merge_sort, quick_sort, timer


def benchmark(size=3000, repeats=3):
    shuffled = list(range(size))
    Random(42).shuffle(shuffled)
    cases = (
        ("Случайный", shuffled),
        ("По возрастанию", list(range(size))),
        ("По убыванию", list(range(size - 1, -1, -1))),
        ("Все равны", [7] * size),
    )

    rows = []
    for name, values in cases:
        expected = sorted(values)
        measurements = []
        for algorithm in (merge_sort, quick_sort):
            measured = timer(algorithm)
            times = []
            for _ in range(repeats):
                result, seconds = measured(values)
                if result != expected:
                    raise AssertionError(f"Ошибка в {algorithm.__name__}")
                times.append(seconds)
            measurements.append(median(times))
        rows.append((name, *measurements))
    return rows


if __name__ == "__main__":
    print("3000 элементов, 3 повтора, медиана. Время в миллисекундах.")
    print(f"{'Массив':<18} {'mergesort':>12} {'quicksort':>12} {'quick / merge':>14}")
    for name, merge_time, quick_time in benchmark():
        print(f"{name:<18} {merge_time * 1000:>12.3f} "
              f"{quick_time * 1000:>12.3f} {quick_time / merge_time:>14.2f}")
