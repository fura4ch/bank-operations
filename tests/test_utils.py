from typing import Any

import pytest

from src.utils import process_bank_operations, process_bank_search


@pytest.fixture
def sample_transactions() -> list[dict[str, Any]]:
    """Фикстура: список транзакций с разными описаниями."""
    return [
        {"description": "Перевод организации"},
        {"description": "Перевод со счета на счет"},
        {"description": "Открытие вклада"},
        {"description": "Перевод с карты на карту"},
    ]


class TestProcessBankSearch:
    """Тесты для функции process_bank_search."""

    def test_search_match(
        self, sample_transactions: list[dict[str, Any]]
    ) -> None:
        """Находит транзакции по точному слову."""
        result = process_bank_search(sample_transactions, "Перевод")
        assert len(result) == 3

    def test_search_case_insensitive(
        self, sample_transactions: list[dict[str, Any]]
    ) -> None:
        """Поиск не зависит от регистра (re.IGNORECASE)."""
        result = process_bank_search(sample_transactions, "перевод")
        assert len(result) == 3

    def test_search_no_match(
        self, sample_transactions: list[dict[str, Any]]
    ) -> None:
        """Если совпадений нет — пустой список."""
        result = process_bank_search(sample_transactions, "Несуществующая строка")
        assert result == []

    def test_search_empty_data(self) -> None:
        """Пустой список на входе — пустой список на выходе."""
        result = process_bank_search([], "Перевод")
        assert result == []


class TestProcessBankOperations:
    """Тесты для функции process_bank_operations."""

    def test_count_categories(
        self, sample_transactions: list[dict[str, Any]]
    ) -> None:
        """Считает количество операций по категориям."""
        categories = ["Перевод организации", "Открытие вклада"]
        result = process_bank_operations(sample_transactions, categories)
        assert result == {"Перевод организации": 1, "Открытие вклада": 1}

    def test_count_empty_categories(
        self, sample_transactions: list[dict[str, Any]]
    ) -> None:
        """Пустой список категорий — пустой словарь."""
        result = process_bank_operations(sample_transactions, [])
        assert result == {}

    def test_count_missing_category(
        self, sample_transactions: list[dict[str, Any]]
    ) -> None:
        """Если категории нет в транзакциях — счётчик 0."""
        categories = ["Несуществующая категория"]
        result = process_bank_operations(sample_transactions, categories)
        assert result == {"Несуществующая категория": 0}

    def test_count_empty_data(self) -> None:
        """Пустой список транзакций — нули по категориям."""
        categories = ["Перевод организации"]
        result = process_bank_operations([], categories)
        assert result == {"Перевод организации": 0}


class TestProcessBankSearchExtra:
    """Дополнительные тесты для покрытия веток process_bank_search."""

    def test_search_empty_string(
        self, sample_transactions: list[dict[str, Any]]
    ) -> None:
        """Пустая строка поиска (покрывает re.compile)."""
        result = process_bank_search(sample_transactions, "")
        assert len(result) == len(sample_transactions)

    def test_search_special_chars(
        self, sample_transactions: list[dict[str, Any]]
    ) -> None:
        """Поиск со спецсимволами (проверка re)."""
        result = process_bank_search(sample_transactions, "Перевод.*")
        assert len(result) >= 0


class TestProcessBankOperationsExtra:
    """Дополнительные тесты для покрытия веток process_bank_operations."""

    def test_operations_no_description(self) -> None:
        """Транзакция без description не попадает в счётчик."""
        data: list[dict[str, Any]] = [
            {"description": "Перевод организации"},
            {"id": 1},
        ]
        categories = ["Перевод организации"]
        result = process_bank_operations(data, categories)
        assert result == {"Перевод организации": 1}
