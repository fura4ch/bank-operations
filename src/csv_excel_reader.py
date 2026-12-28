"""Модуль для чтения финансовых операций из CSV и Excel файлов."""

from typing import Any, Dict, List

import pandas as pd


def read_csv_transactions(file_path: str) -> List[Dict[Any, Any]]:
    """..."""
    try:
        df = pd.read_csv(file_path)
        return df.to_dict(orient="records")
    except FileNotFoundError:
        return []


def read_excel_transactions(file_path: str) -> List[Dict[Any, Any]]:
    """..."""
    try:
        df = pd.read_excel(file_path)
        return df.to_dict(orient="records")
    except FileNotFoundError:
        return []
