import json
import logging
from datetime import datetime, timedelta
from typing import Optional, Callable, Any
import pandas as pd

# Настраиваем логирование (полезно для отладки)
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


# --- Декоратор для сохранения отчетов ---
def save_report(filename: Optional[str] = None):
    """
    Декоратор, который сохраняет результат функции-отчета в файл.
    Если filename не передан, используется имя по умолчанию.
    """

    def decorator(func: Callable) -> Callable:
        def wrapper(*args, **kwargs) -> Any:
            result = func(*args, **kwargs)

            # Если результат — DataFrame, конвертируем его в JSON для сохранения
            if isinstance(result, pd.DataFrame):
                result_to_save = result.to_dict(orient='records')
            else:
                result_to_save = result

            # Определяем имя файла
            if filename:
                filepath = f"reports_output/{filename}"
            else:
                # Имя по умолчанию: report_YYYY-MM-DD_HH-MM-SS.json
                timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                filepath = f"reports_output/report_{timestamp}.json"

            # Создаем папку, если ее нет
            import os
            os.makedirs("reports_output", exist_ok=True)

            # Сохраняем в файл
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(result_to_save, f, ensure_ascii=False, indent=2, default=str)

            logger.info(f"Отчет сохранен в {filepath}")
            return result

        return wrapper

    return decorator


# --- Функции отчетов ---

@save_report("spending_by_category.json")
def spending_by_category(transactions: pd.DataFrame, category: str, date: Optional[str] = None) -> pd.DataFrame:
    """Траты по заданной категории за последние 3 месяца."""
    if date:
        end_date = datetime.strptime(date, "%Y-%m-%d")
    else:
        end_date = datetime.now()

    start_date = end_date - timedelta(days=90)  # Примерно 3 месяца

    # Приводим колонку с датой к datetime (на всякий случай)
    transactions['Дата операции'] = pd.to_datetime(transactions['Дата операции'])

    # Фильтруем по дате и категории, оставляем только траты (сумма < 0)
    filtered = transactions[
        (transactions['Дата операции'] >= start_date) &
        (transactions['Дата операции'] <= end_date) &
        (transactions['Категория'] == category) &
        (transactions['Сумма платежа'] < 0)
        ]

    return filtered[['Дата операции', 'Сумма платежа', 'Описание']]


@save_report("spending_by_weekday.json")
def spending_by_weekday(transactions: pd.DataFrame, date: Optional[str] = None) -> pd.DataFrame:
    """Средние траты в каждый из дней недели за последние 3 месяца."""
    if date:
        end_date = datetime.strptime(date, "%Y-%m-%d")
    else:
        end_date = datetime.now()

    start_date = end_date - timedelta(days=90)

    transactions['Дата операции'] = pd.to_datetime(transactions['Дата операции'])

    # Фильтруем по дате и тратам
    filtered = transactions[
        (transactions['Дата операции'] >= start_date) &
        (transactions['Дата операции'] <= end_date) &
        (transactions['Сумма платежа'] < 0)
        ].copy()

    # Добавляем колонку с днем недели (0 = понедельник, 6 = воскресенье)
    filtered['day_of_week'] = filtered['Дата операции'].dt.day_of_week

    # Считаем средние траты по дням
    result = filtered.groupby('day_of_week')['Сумма платежа'].mean().reset_index()
    result['Сумма платежа'] = result['Сумма платежа'].abs().round(2)

    # Переименовываем дни для красоты
    days_map = {0: 'Понедельник', 1: 'Вторник', 2: 'Среда', 3: 'Четверг', 4: 'Пятница', 5: 'Суббота', 6: 'Воскресенье'}
    result['day_of_week'] = result['day_of_week'].map(days_map)

    return result


@save_report("spending_by_workday.json")
def spending_by_workday(transactions: pd.DataFrame, date: Optional[str] = None) -> pd.DataFrame:
    """Средние траты в рабочий и выходной день за последние 3 месяца."""
    if date:
        end_date = datetime.strptime(date, "%Y-%m-%d")
    else:
        end_date = datetime.now()

    start_date = end_date - timedelta(days=90)

    transactions['Дата операции'] = pd.to_datetime(transactions['Дата операции'])

    filtered = transactions[
        (transactions['Дата операции'] >= start_date) &
        (transactions['Дата операции'] <= end_date) &
        (transactions['Сумма платежа'] < 0)
        ].copy()

    # 0-4 это Пн-Пт (рабочие), 5-6 это Сб-Вс (выходные)
    filtered['is_weekend'] = filtered['Дата операции'].dt.day_of_week >= 5

    # Считаем средние
    result = filtered.groupby('is_weekend')['Сумма платежа'].mean().reset_index()
    result['Сумма платежа'] = result['Сумма платежа'].abs().round(2)

    # Меняем True/False на слова
    result['is_weekend'] = result['is_weekend'].map({True: 'Выходной', False: 'Рабочий'})

    return result


if __name__ == "__main__":
    from utils import load_transactions

    print("Загрузка данных...")
    df = load_transactions()

    print("\n1. Траты по категории 'Супермаркеты' за 3 месяца:")
    cat_report = spending_by_category(df, 'Супермаркеты', '2021-12-20')
    print(cat_report.head())
    print(f"Всего найдено строк: {len(cat_report)}")

    print("\n2. Средние траты по дням недели:")
    weekday_report = spending_by_weekday(df, '2021-12-20')
    print(weekday_report)

    print("\n3. Средние траты в рабочий/выходной день:")
    workday_report = spending_by_workday(df, '2021-12-20')
    print(workday_report)

    print("\nПроверь папку 'reports_output' в корне проекта — там должны появиться JSON-файлы.")
