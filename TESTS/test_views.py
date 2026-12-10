import pytest
from datetime import datetime
from views import get_greeting, get_top_transactions
import pandas as pd


def test_get_greeting():
    """Проверяет правильность приветствия в разное время."""
    assert get_greeting(datetime(2021, 12, 20, 8, 0)) == "Доброе утро"
    assert get_greeting(datetime(2021, 12, 20, 14, 0)) == "Добрый день"
    assert get_greeting(datetime(2021, 12, 20, 20, 0)) == "Добрый вечер"
    assert get_greeting(datetime(2021, 12, 20, 2, 0)) == "Доброй ночи"


def test_get_top_transactions():
    """Проверяет, что топ-5 транзакций возвращается корректно."""
    # Создаем тестовый DataFrame
    data = {
        'Статус': ['OK', 'OK', 'OK', 'FAILED'],
        'Сумма платежа': [-100, -5000, -300, -10000],
        'Дата операции': pd.to_datetime(['2021-12-20', '2021-12-20', '2021-12-20', '2021-12-20']),
        'Категория': ['Еда', 'ЖКХ', 'Такси', 'Перевод'],
        'Описание': ['Пятерочка', 'Квартира', 'Яндекс', 'Друг']
    }
    df = pd.DataFrame(data)
    top_5 = get_top_transactions(df, 5)

    # Проверяем, что FAILED не попал в топ
    assert len(top_5) == 3
    # Проверяем, что первая транзакция самая крупная по модулю (5000)
    assert top_5[0]['amount'] == -5000