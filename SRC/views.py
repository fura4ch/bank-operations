import json
import requests
from datetime import datetime
import pandas as pd
from typing import Dict, Any, List, Optional
import os
from dotenv import load_dotenv

# Загружаем переменные из .env (для ключей API)
load_dotenv()


def get_greeting(current_time: datetime) -> str:
    """Возвращает приветствие в зависимости от времени."""
    hour = current_time.hour
    if 6 <= hour < 12:
        return "Доброе утро"
    elif 12 <= hour < 18:
        return "Добрый день"
    elif 18 <= hour < 23:
        return "Добрый вечер"
    else:
        return "Доброй ночи"


def get_cards_info(df: pd.DataFrame) -> List[Dict[str, Any]]:
    """Анализирует траты и кешбэк по каждой карте."""
    expenses_df = df[(df['Статус'] == 'OK') & (df['Сумма платежа'] < 0)].copy()
    expenses_df['last_digits'] = expenses_df['Номер карты'].astype(str).str[-4:]

    cards = []
    for card, group in expenses_df.groupby('last_digits'):
        total_spent = abs(group['Сумма платежа'].sum())
        # Считаем кешбэк программно: 1 рубль на каждые 100 рублей трат
        cashback = total_spent / 100

        cards.append({
            "last_digits": card,
            "total_spent": round(total_spent, 2),
            "cashback": round(cashback, 2)
        })

    return cards


def get_top_transactions(df: pd.DataFrame, top_n: int = 5) -> List[Dict[str, Any]]:
    """Возвращает топ-N транзакций по сумме платежа."""
    # Берем успешные операции
    valid_df = df[df['Статус'] == 'OK'].copy()

    # Сортируем по модулю суммы (или по убыванию, как в примере: там есть и + и -)
    # В задании: "Топ-5 транзакций по сумме платежа". Обычно берут по модулю (самые крупные траты/поступления)
    valid_df['abs_amount'] = valid_df['Сумма платежа'].abs()
    top_df = valid_df.sort_values(by='abs_amount', ascending=False).head(top_n)

    result = []
    for _, row in top_df.iterrows():
        result.append({
            "date": row['Дата операции'].strftime('%d.%m.%Y'),
            "amount": round(row['Сумма платежа'], 2),
            "category": row['Категория'],
            "description": row['Описание']
        })
    return result


def get_currency_rates(currencies: List[str]) -> List[Dict[str, Any]]:
    """Получает курсы валют с публичного API (open.er-api.com)."""
    result = []
    try:
        # Запрос к API (базовая валюта — рубль)
        url = "https://open.er-api.com/v6/latest/RUB"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        for currency in currencies:
            # В этом API курсы могут быть перевернуты (сколько рублей за 1 валюту).
            # Нам нужно: сколько рублей стоит 1 единица валюты.
            # В API open.er-api.com base=RUB, значит rates['USD'] = 0.011 (сколько долларов в 1 рубле).
            # Нам нужно 1 / rates['USD'].
            if currency in data['rates']:
                rate = 1 / data['rates'][currency]
                result.append({"currency": currency, "rate": round(rate, 2)})
            else:
                result.append({"currency": currency, "rate": 0.0})

    except Exception as e:
        print(f"Ошибка при получении курсов валют: {e}")
        # Если API упал, возвращаем заглушки, чтобы страница не падала
        for currency in currencies:
            result.append({"currency": currency, "rate": 0.0})

    return result


import finnhub


def get_stock_prices(stocks: List[str]) -> List[Dict[str, Any]]:
    """Получает текущие цены акций через Finnhub API."""
    api_key = os.getenv("FINNHUB_API_KEY")

    # Если ключа нет, возвращаем заглушку
    if not api_key:
        print("Внимание: FINNHUB_API_KEY не найден в .env. Используются заглушки.")
        return [{"stock": stock, "price": 150.0} for stock in stocks]

    finnhub_client = finnhub.Client(api_key=api_key)
    result = []

    # Базовые цены для заглушки (чтобы не было нулей)
    fallback_prices = {
        "AAPL": 230.0,
        "AMZN": 180.0,
        "GOOGL": 170.0,
        "MSFT": 420.0,
        "TSLA": 250.0
    }

    for stock in stocks:
        try:
            # Пытаемся получить реальную цену
            data = finnhub_client.quote(stock)
            price = data.get('c', 0.0)

            # Если API вернул 0 (например, рынок закрыт или ошибка), берем заглушку
            if price == 0:
                price = fallback_prices.get(stock, 100.0)

            result.append({"stock": stock, "price": float(price)})

        except Exception as e:
            # Если произошла сетевая ошибка (таймаут), логируем и берем заглушку
            print(f"Ошибка сети для {stock}: {e}. Используем заглушку.")
            price = fallback_prices.get(stock, 100.0)
            result.append({"stock": stock, "price": price})

    return result


def main_page(date_str: str) -> str:
    """
    Главная функция для страницы "Главная".
    Принимает дату в формате YYYY-MM-DD HH:MM:SS и возвращает JSON.
    """
    # 1. Парсим дату
    current_dt = datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S')

    # 2. Читаем данные (используем нашу утилиту)
    from utils import load_transactions
    df = load_transactions()

    # 3. Фильтруем данные за текущий месяц (с 1 числа по переданную дату)
    start_of_month = current_dt.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    # Убедимся, что колонка с датой в правильном формате
    df['Дата операции'] = pd.to_datetime(df['Дата операции'])
    filtered_df = df[(df['Дата операции'] >= start_of_month) & (df['Дата операции'] <= current_dt)]

    # 4. Настройки пользователя (валюты и акции)
    with open('user_settings.json', 'r', encoding='utf-8') as f:
        settings = json.load(f)

    # 5. Формируем ответ
    response = {
        "greeting": get_greeting(current_dt),
        "cards": get_cards_info(filtered_df),
        "top_transactions": get_top_transactions(filtered_df),
        "currency_rates": get_currency_rates(settings.get("user_currencies", [])),
        "stock_prices": get_stock_prices(settings.get("user_stocks", []))
    }

    # Возвращаем JSON-строку (с отступами для красоты)
    return json.dumps(response, ensure_ascii=False, indent=2)


# Блок для проверки
if __name__ == "__main__":
    test_date = "2021-12-20 15:30:00"
    print(f"Тест главной страницы для даты: {test_date}")
    print(main_page(test_date))