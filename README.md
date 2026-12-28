# Обработка банковских операций
## Описание:
Модуль для фильтрации и сортировки банковских операций по статусу и дате выполнения.
## Установка:
### 1. Клонируйте репозиторий:
- git clone https://github.com/ваш-username/bank-operations.git
### 2. Установите зависимости:
```
pip install -r requirements.txt
```
## Использование:
### Основные функции модуля:

### 1. Фильтрация операций по статусу:
```
from src.processing import filter_by_state
executed_operations = filter_by_state(operations_list)
```
### 2.Сортировка операций по дате:
```
from src.processing import sort_by_date
sorted_operations = sort_by_date(operations_list)
```
## Пример данных:
Для тестирования можно использовать следующий формат данных:
```
operations = [
    {'id': 1, 'state': 'EXECUTED', 'date': '2023-01-01'},
    {'id': 2, 'state': 'CANCELED', 'date': '2023-01-02'}
]
```
## Проверка качества кода:
Проект использует следующие инструменты:
+ flake8 - проверка стиля кода
+ mypy - проверка типов
+ black - автоматическое форматирование
+ pytest - запуск тестов
## Документация:
Полная документация по функциям доступна в docstrings модуля processing.py.
## Лицензия:
Этот проект лицензирован по ***лицензии MIT***.
## Поиск и подсчет операций

Модуль `src.utils` содержит функции для поиска и подсчета операций.

### process_bank_search

Ищет транзакции по строке в описании (с использованием `re`).

```python
from src.utils import process_bank_search

results = process_bank_search(transactions, "Перевод")
```

## Запуск приложения

```bash
poetry run python -m src.main
```

## E-commerce ядро (ООП)

Реализованы классы `Product` и `Category` в `src/models.py`:

- `Product` — товар (`name`, `description`, `price`, `quantity`).
- `Category` — категория (`name`, `description`, `products` — список `Product`).
- Классовые счётчики `Category.category_count` и `Category.product_count`
  заполняются автоматически при инициализации объектов.
- `load_from_json(path)` — загрузка категорий и товаров из JSON в объекты.

Тесты: `tests/test_models.py` — инициализация, счётчики, `__repr__`, загрузка из JSON.