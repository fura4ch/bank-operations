import pandas as pd
import pytest
from reports import spending_by_category, spending_by_weekday
# Создаем тестовые данные для отчетов
@pytest.fixture
def sample_df():
    data = {
        'Дата операции': pd.to_datetime(['2021-12-20', '2021-12-21', '2021-11-15']),
        'Сумма платежа': [-100, -200, -50],
        'Категория': ['Супермаркеты', 'Супермаркеты', 'Такси'],
        'Описание': ['Лента', 'Магнит', 'Яндекс']
    }
    return pd.DataFrame(data)

def test_spending_by_category(sample_df):
    """Проверяет фильтрацию по категории."""
    result = spending_by_category(sample_df, 'Супермаркеты', '2021-12-25')
    assert len(result) == 2  # Должно найти 2 транзакции из 3

def test_spending_by_weekday(sample_df):
    """Проверяет, что функция возвращает данные по дням недели."""
    result = spending_by_weekday(sample_df, '2021-12-25')
    assert not result.empty