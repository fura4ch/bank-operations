import json
from datetime import datetime
from utils import load_transactions
from views import main_page
from services import simple_search, investment_bank
from reports import spending_by_category, spending_by_weekday, spending_by_workday


def run_main():
    print("=== Анализ транзакций ===")

    # 1. Читаем данные
    df = load_transactions()
    print(f"Загружено транзакций: {len(df)}")

    # 2. Тестируем главную страницу
    print("\n--- Главная страница (данные за декабрь 2021) ---")
    # Укажем дату в формате YYYY-MM-DD HH:MM:SS
    json_response = main_page("2021-12-20 15:30:00")
    # Выводим красиво (первые 500 символов, чтобы не засорять консоль)
    print(json_response[:500] + "...\n")

    # 3. Тестируем сервисы
    print("--- Сервисы ---")
    # Поиск по слову "Лента"
    txs = df.to_dict(orient='records')
    found = simple_search(txs, "лента")
    print(f"Найдено транзакций по запросу 'лента': {len(found)}")

    # Инвесткопилка за декабрь с шагом 50
    saved = investment_bank("2021-12", txs, 50)
    print(f"Инвесткопилка (шаг 50 руб): {saved} руб.")

    # 4. Тестируем отчеты
    print("\n--- Отчеты ---")
    print("Траты по категории 'Супермаркеты':")
    cat_report = spending_by_category(df, 'Супермаркеты', '2021-12-20')
    print(f"  Найдено {len(cat_report)} транзакций")

    print("Средние траты по дням недели:")
    weekday_report = spending_by_weekday(df, '2021-12-20')
    print(weekday_report)

    print("\nГотово! Проверь папку 'reports_output'.")


if __name__ == "__main__":
    run_main()