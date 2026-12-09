"""Главный модуль для взаимодействия с пользователем."""

from typing import Any, Dict, List

from src.csv_excel_reader import read_csv_transactions, read_excel_transactions
from src.processing import filter_by_state, sort_by_date
from src.utils import load_transactions, process_bank_search


def get_transactions_from_file(file_type: str) -> List[Dict[str, Any]]:
    """Загружает транзакции из файла по типу."""
    if file_type == "1":
        return load_transactions("data/operations.json")
    elif file_type == "2":
        return read_csv_transactions("data/transactions.csv")
    elif file_type == "3":
        return read_excel_transactions("data/transactions_excel.xlsx")
    return []


def get_status() -> str:
    """Запрашивает у пользователя статус с валидацией."""
    valid_statuses = ["EXECUTED", "CANCELED", "PENDING"]
    while True:
        status = input(
            "Введите статус, по которому необходимо выполнить фильтрацию. "
            "Доступные для фильтровки статусы: EXECUTED, CANCELED, PENDING\n"
        ).upper()
        if status in valid_statuses:
            print(f'Операции отфильтрованы по статусу "{status}"')
            return status
        print(f'Статус операции "{status}" недоступен.')


def main() -> None:
    """Главная функция приложения."""
    print("Привет! Добро пожаловать в программу работы с банковскими транзакциями.")
    print("Выберите необходимый пункт меню:")
    print("1. Получить информацию о транзакциях из JSON-файла")
    print("2. Получить информацию о транзакциях из CSV-файла")
    print("3. Получить информацию о транзакциях из XLSX-файла")

    file_type = input("Ваш выбор: ")
    file_map = {"1": "JSON", "2": "CSV", "3": "XLSX"}
    print(f"Для обработки выбран {file_map.get(file_type, 'JSON')}-файл.")

    transactions = get_transactions_from_file(file_type)
    status = get_status()
    transactions = filter_by_state(transactions, status)

    sort_choice = input("Отсортировать операции по дате? Да/Нет\n").lower()
    if sort_choice in ["да", "yes"]:
        order = input("Отсортировать по возрастанию или по убыванию?\n").lower()
        reverse = order in ["по убыванию", "убывание"]
        transactions = sort_by_date(transactions, reverse=reverse)

    rub_choice = input("Выводить только рублевые транзакции? Да/Нет\n").lower()
    if rub_choice in ["да", "yes"]:
        transactions = [
            t for t in transactions if t.get("operationAmount", {}).get("currency", {}).get("code") == "RUB"
        ]

    search_choice = input("Отфильтровать список транзакций по определенному слову в описании? Да/Нет\n").lower()
    if search_choice in ["да", "yes"]:
        search_word = input("Введите слово для поиска: ")
        transactions = process_bank_search(transactions, search_word)

    print("Распечатываю итоговый список транзакций...\n")
    if not transactions:
        print("Не найдено ни одной транзакции, подходящей под ваши условия фильтрации")
        return

    print(f"Всего банковских операций в выборке: {len(transactions)}\n")
    for t in transactions:
        date_str = t.get("date", "")[:10]
        print(f"{date_str} {t.get('description', '')}")
        amount = t.get("operationAmount", {}).get("amount", "")
        currency = t.get("operationAmount", {}).get("currency", {}).get("name", "")
        print(f"Сумма: {amount} {currency}")


