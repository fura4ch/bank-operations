import pandas as pd
from typing import List, Dict, Any
from pathlib import Path


def load_transactions(file_path: str = 'data/operations.xls') -> pd.DataFrame:
    """
    Читает Excel-файл с транзакциями (.xls) и возвращает DataFrame.
    """
    try:
        # Указываем движок xlrd для старых форматов .xls
        df = pd.read_excel(file_path, engine='calamine')

        # Приводим колонку с датой к формату datetime
        if 'Дата операции' in df.columns:
            df['Дата операции'] = pd.to_datetime(df['Дата операции'], dayfirst=True)

        return df
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл по пути {file_path} не найден.")
    except Exception as e:
        raise Exception(f"Ошибка при чтении файла: {e}")


def get_transactions_list(file_path: str = 'data/operations.xls') -> List[Dict[str, Any]]:
    """
    Возвращает список словарей с транзакциями.
    """
    df = load_transactions(file_path)
    return df.to_dict(orient='records')
if __name__ == "__main__":
    df = load_transactions()
    print("Файл успешно прочитан!")
    print(df.head())