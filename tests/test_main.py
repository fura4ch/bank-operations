from unittest.mock import MagicMock, patch

import pytest

from src.main import main


@patch("src.main.input", side_effect=["1", "EXECUTED", "нет", "нет", "нет"])
def test_main_basic(mock_input: MagicMock, capsys: pytest.CaptureFixture[str]) -> None:
    """Тестирует базовый сценарий работы main (без сортировки и фильтров)."""
    main()
    captured = capsys.readouterr()
    assert "Привет!" in captured.out
    assert (
        "Всего банковских операций в выборке" in captured.out
        or "Не найдено ни одной транзакции" in captured.out
    )


@patch(
    "src.main.input",
    side_effect=["1", "EXECUTED", "да", "по возрастанию", "да", "да", "Перевод"],
)
def test_main_with_filters(
    mock_input: MagicMock, capsys: pytest.CaptureFixture[str]
) -> None:
    """Тестирует сценарий с сортировкой и фильтрами."""
    main()
    captured = capsys.readouterr()
    assert "Привет!" in captured.out
