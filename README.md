## Чтение CSV и Excel

Модуль `src.csv_excel_reader` содержит функции для чтения финансовых операций из CSV и Excel.

### read_csv_transactions
Принимает путь к CSV-файлу и возвращает список словарей с транзакциями.

```python
from src.csv_excel_reader import read_csv_transactions

transactions = read_csv_transactions("data/transactions.csv")
read_excel_transactions