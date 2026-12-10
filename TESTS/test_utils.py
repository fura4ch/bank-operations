import pytest
from utils import load_transactions
def test_load_transactions_returns_dataframe():
    """Проверяет, что функция чтения возвращает DataFrame и он не пустой."""
    df = load_transactions('data/operations.xls')
    assert not df.empty
    assert 'Дата операции' in df.columns
    assert 'Сумма платежа' in df.columns