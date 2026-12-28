"""Модели интернет-магазина: товары и категории."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, cast


class Product:
    """Товар: имя, описание, цена, количество на складе."""

    name: str
    description: str
    price: float
    quantity: int

    def __init__(
        self, name: str, description: str, price: float, quantity: int
    ) -> None:
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    def __repr__(self) -> str:
        return (
            f"Product(name={self.name!r}, description={self.description!r}, "
            f"price={self.price}, quantity={self.quantity})"
        )


class Category:
    """Категория: имя, описание и список товаров."""

    category_count: int = 0
    product_count: int = 0

    name: str
    description: str
    products: list[Product]

    def __init__(
        self, name: str, description: str, products: list[Product]
    ) -> None:
        self.name = name
        self.description = description
        self.products = products
        Category.category_count += 1
        Category.product_count += len(products)

    def __repr__(self) -> str:
        return (
            f"Category(name={self.name!r}, description={self.description!r}, "
            f"products={len(self.products)})"
        )


def load_from_json(path: str | Path) -> list[Category]:
    """Загружает категории и товары из JSON-файла и создаёт объекты."""
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    data = cast(list[dict[str, Any]], raw)
    categories: list[Category] = []
    for item in data:
        products = [
            Product(
                name=product["name"],
                description=product["description"],
                price=product["price"],
                quantity=product["quantity"],
            )
            for product in item["products"]
        ]
        categories.append(
            Category(
                name=item["name"],
                description=item["description"],
                products=products,
            )
        )
    return categories
