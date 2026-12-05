# Лабораторная работа № 4. Алгоритмы и структуры данных

`algorithmic-toolkit` — пакет Python с алгоритмами, структурой данных, генераторами тестовых наборов и benchmark.

## Структура проекта

- `src/algorithms/recurrence.py` — рекуррентная задача числа Фибоначчи.
- `src/algorithms/sorting.py` — квадратичная сортировка пузырьком Bubble sort и эффективная сортировка слиянием Merge sort.
- `src/algorithms/stack.py` — структура данных — стек.
- `src/algorithms/generators.py` — генераторы пяти типов списков.
- `src/algorithms/benchmark.py` — измерение времени сортировок и запись CSV.
- `tests/` — тесты всех модулей.

## Установка

Требуется Python 3.10+. Команды выполняются из корневой папки проекта.

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Пример использования

Запустить `python` и выполнить:

```python
from algorithms.recurrence import fibonacci_iterative, fibonacci_recursive
from algorithms.sorting import bubble_sort, merge_sort
from algorithms.stack import Stack

print(fibonacci_iterative(10))
print(fibonacci_recursive(10))
print(bubble_sort([3, 1, 2]))
print(merge_sort([3, 1, 2]))

stack = Stack()
stack.push(10)
print(stack.pop())
```

Выход из интерпретатора: `exit()`.

## Сложность алгоритмов

| Алгоритм | Лучший случай | Средний / худший случай | Доп. память |
| --- | --- | --- | --- |
| Фибоначчи (итеративный) | O(n) | O(n) | O(1) |
| Фибоначчи (рекурсивный) | O(2ⁿ) | O(2ⁿ) | O(n) |
| Bubble sort | O(n) | O(n²) | O(1) |
| Merge sort | O(n log n) | O(n log n) | O(n) |

## Benchmark

Сравниваются две сортировки на случайных, отсортированных, обратно отсортированных, почти отсортированных списках и списках с повторениями. Размеры: 100, 500, 1000, 2000; пять повторений; seed = 42. Используются независимые копии данных, `perf_counter()` и медиана времени в секундах.

Запуск:

```bash
python -m algorithms.benchmark
```

Создаётся `results.csv` (40 записей, 200 измерений).

Просмотр в PowerShell:

```powershell
Get-Content results.csv
(Import-Csv results.csv).Count
```

Просмотр в macOS:

```bash
cat results.csv
wc -l results.csv
```

### Результаты эксперимента

Время для 2000 элементов, мс:

| Данные | Bubble sort | Merge sort |
| --- | ---: | ---: |
| random | 413.032 | 8.930 |
| sorted | 0.276 | 6.173 |
| reversed | 546.827 | 6.322 |
| nearly_sorted | 252.745 | 7.434 |
| duplicates | 337.206 | 8.513 |

Merge sort быстрее на большинстве наборов. На отсортированных данных Bubble sort быстрее благодаря досрочному завершению. При удвоении размера обратно отсортированного списка с 1000 до 2000 время Bubble sort увеличилось примерно в 4.13 раза, что соответствует с O(n²). 

## Тестирование


```bash
python -m pytest
python -m pytest --cov=algorithms --cov-report=term-missing
ruff check .
```

Результаты: 133 теста пройдены, покрытие 99%, Ruff — без ошибок. 