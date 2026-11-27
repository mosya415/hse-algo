"""Сравнение последовательных вставок и построения снизу вверх."""

from random import Random
from statistics import median
from time import perf_counter

from homework_7.makeheap.makeheap import makeheap, makeheap_n_log_n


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
            measurements = []
            for algorithm in (makeheap_n_log_n, makeheap):
                times = []
                for _ in range(repeats):
                    values = source.copy()
                    start = perf_counter()
                    result = algorithm(values)
                    seconds = perf_counter() - start
                    if result is not values or any(
                        values[(i - 1) // 2] > values[i]
                        for i in range(1, size)
                    ):
                        raise AssertionError(f"Ошибка в {algorithm.__name__}")
                    times.append(seconds)
                measurements.append(median(times))
            rows.append((size, name, *measurements))
    return rows


if __name__ == "__main__":
    print("3 повтора, медиана. Время в миллисекундах.")
    print(f"{'n':>6} {'Массив':<16} {'n log n':>12} {'n':>12} {'отношение':>12}")
    for size, name, insertion_time, bottom_up_time in benchmark():
        print(f"{size:>6} {name:<16} {insertion_time * 1000:>12.3f} "
              f"{bottom_up_time * 1000:>12.3f} {insertion_time / bottom_up_time:>12.2f}")
