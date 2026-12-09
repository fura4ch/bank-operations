"""Модуль для работы с JSON-файлами и обработки транзакций."""

import json
import logging
import re
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

# Создаем папку logs, если ее нет
log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)

# Настройка логгера для модуля utils
utils_logger = logging.getLogger("utils")
utils_logger.setLevel(logging.DEBUG)

# Форматтер
utils_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

# Файловый обработчик
utils_file_handler = logging.FileHandler(log_dir / "utils.log", mode="w", encoding="utf-8")
utils_file_handler.setFormatter(utils_formatter)

# Добавляем обработчик к логгеру
utils_logger.addHandler(utils_file_handler)


def load_transactions(file_path: str) -> List[Dict[str, Any]]:
    """
    Загружает список транзакций из JSON-файла.

    Args:
        file_path: Путь к JSON-файлу.

    Returns:
        Список словарей с транзакциями. Пустой список, если файл пуст,
        содержит не список или не найден.
    """
    utils_logger.debug(f"Попытка загрузки транзакций из файла: {file_path}")
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            utils_logger.error(f"Файл {file_path} содержит не список")
            return []
        utils_logger.info(f"Успешно загружено {len(data)} транзакций из {file_path}")
        return data
    except FileNotFoundError:
        utils_logger.error(f"Файл не найден: {file_path}")
        return []
    except json.JSONDecodeError:
        utils_logger.error(f"Ошибка декодирования JSON в файле: {file_path}")
        return []


def process_bank_search(data: List[Dict[str, Any]], search: str) -> List[Dict[str, Any]]:
    """
    Фильтрует транзакции по строке поиска в описании.

    Args:
        data: Список словарей с транзакциями.
        search: Строка для поиска в поле description.

    Returns:
        Список транзакций, в описании которых есть искомая строка.
    """
    pattern = re.compile(search, re.IGNORECASE)
    return [item for item in data if pattern.search(item.get("description", ""))]


def process_bank_operations(data: List[Dict[str, Any]], categories: List[str]) -> Dict[str, int]:
    """
    Подсчитывает количество операций по категориям.

    Args:
        data: Список словарей с транзакциями.
        categories: Список категорий для подсчета (по полю description).

    Returns:
        Словарь, где ключи — категории, значения — количество операций.
    """
    counter = Counter(item.get("description") for item in data if item.get("description") in categories)
    return {category: counter.get(category, 0) for category in categories}
