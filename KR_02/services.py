import pandas as pd
from typing import List, Dict, Any


def simple_search(transactions: List[Dict[str, Any]], search_str: str) -> List[Dict[str, Any]]:
    """Возвращает список транзакций, содержащих строку поиска в описании или категории."""
    search_lower = search_str.lower()
    result = []

    for tx in transactions:
        description = str(tx.get('Описание', '')).lower()
        category = str(tx.get('Категория', '')).lower()

        if search_lower in description or search_lower in category:
            result.append(tx)

    return result


def investment_bank(month: str, transactions: List[Dict[str, Any]], limit: int) -> float:
    """Считает сумму, которую удалось бы отложить в «Инвесткопилку»."""
    total_saved = 0.0

    for tx in transactions:
        date_str = str(tx.get('Дата операции', ''))
        if date_str.startswith(month):
            amount = abs(float(tx.get('Сумма операции', 0)))
            remainder = amount % limit
            if remainder != 0:
                saved = limit - remainder
                total_saved += saved

    return round(total_saved, 2)