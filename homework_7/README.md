# Домашнее задание 7

- `makeheap/` - два способа построить minheap и сравнение времени
- `kth_minheap/` - k-й наибольший элемент со своей кучей и с heapq
- `heapsort/` - сортировка кучей на месте и сравнение сортировок

Разборы, примеры и результаты замеров лежат в README внутри каждой папки. Отдельное доказательство линейной сложности находится в [makeheap/complexity.md](makeheap/complexity.md).

Команды запускаются из корня репозитория:

    echo "9 4 7 1 3 6 2" | python3 -m homework_7.makeheap.makeheap
    python3 -m homework_7.makeheap.benchmark
    printf '3 2 1 5 6 4\n2\n' | python3 -m homework_7.kth_minheap.kth_minheap
    echo "4 10 3 5 1 8 2" | python3 -m homework_7.heapsort.heapsort
    python3 -m homework_7.heapsort.benchmark

Тесты у каждой задачи запускаются отдельно из той же папки:

    python3 -m unittest homework_7.makeheap.test_makeheap
    python3 -m unittest homework_7.kth_minheap.test_kth_minheap
    python3 -m unittest homework_7.heapsort.test_heapsort

Тесты написаны на unittest. Для сравнения сортировок импортируется mergesort из `homework_6`, поэтому все команды выполняются из корня репозитория.
