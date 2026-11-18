# Домашнее задание 6

- `compare/` - рекурсивные сортировки, декоратор времени и сравнение
- `iterative/` - итеративные mergesort и quicksort
- `kth/` - k-й наибольший элемент через quickselect

Разбор, сложность и пошаговый пример лежат в README внутри каждой папки.

Команды запускаются из `homework_6`:

    echo "8 3 7 4 9 2 6" | python3 -m compare.compare
    python3 -m compare.benchmark
    echo "8 3 7 4 9 2 6" | python3 -m iterative.iterative
    printf '3 2 1 5 6 4\n2\n' | python3 -m kth.quickselect

Тесты у каждой задачи запускаются отдельно из той же папки:

    python3 -m unittest compare.test_compare
    python3 -m unittest iterative.test_iterative
    python3 -m unittest kth.test_quickselect

Написаны на unittest из стандартной библиотеки. Итеративные сортировки используют функции слияния и разбиения из `compare`, поэтому запуск идёт через `-m` из общей папки домашнего задания.
