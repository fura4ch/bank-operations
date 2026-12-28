from unittest.mock import MagicMock, patch

import pandas as pd

from src.csv_excel_reader import read_csv_transactions, read_excel_transactions


@patch("src.csv_excel_reader.pd.read_csv")
def test_read_csv_transactions(mock_read_csv: MagicMock) -> None:
    """Тестирует чтение CSV с Mock."""
    mock_df = pd.DataFrame([{"id": 1, "amount": 100}, {"id": 2, "amount": 200}])
    mock_read_csv.return_value = mock_df

    result = read_csv_transactions("dummy.csv")

    assert len(result) == 2
    assert result[0]["id"] == 1
    mock_read_csv.assert_called_once_with("dummy.csv")


@patch("src.csv_excel_reader.pd.read_csv")
def test_read_csv_transactions_file_not_found(mock_read_csv: MagicMock) -> None:
    """Если файл не найден — пустой список."""
    mock_read_csv.side_effect = FileNotFoundError

    result = read_csv_transactions("dummy.csv")

    assert result == []


@patch("src.csv_excel_reader.pd.read_excel")
def test_read_excel_transactions(mock_read_excel: MagicMock) -> None:
    """Тестирует чтение Excel с Mock."""
    mock_df = pd.DataFrame([{"id": 1, "amount": 100}, {"id": 2, "amount": 200}])
    mock_read_excel.return_value = mock_df

    result = read_excel_transactions("dummy.xlsx")

    assert len(result) == 2
    assert result[0]["id"] == 1
    mock_read_excel.assert_called_once_with("dummy.xlsx")


@patch("src.csv_excel_reader.pd.read_excel")
def test_read_excel_transactions_file_not_found(mock_read_excel: MagicMock) -> None:
    """Если файл не найден — пустой список."""
    mock_read_excel.side_effect = FileNotFoundError

    result = read_excel_transactions("dummy.xlsx")

    assert result == []
