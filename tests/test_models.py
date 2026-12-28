"""Тесты для классов Product и Category."""

import pytest

from src.models import Category, Product, load_from_json


@pytest.fixture(autouse=True)
def reset_counters() -> None:
    """Сбрасывает классовые счётчики перед каждым тестом."""
    Category.category_count = 0
    Category.product_count = 0


@pytest.fixture
def product() -> Product:
    return Product(
        name="Samsung Galaxy S23 Ultra",
        description="256GB, Серый цвет, 200MP камера",
        price=180000.0,
        quantity=5,
    )


@pytest.fixture
def category(product: Product) -> Category:
    return Category(
        name="Смартфоны",
        description="Смартфоны для удобства жизни",
        products=[product],
    )


def test_product_init(product: Product) -> None:
    assert product.name == "Samsung Galaxy S23 Ultra"
    assert product.description == "256GB, Серый цвет, 200MP камера"
    assert product.price == 180000.0
    assert product.quantity == 5


def test_category_init(category: Category, product: Product) -> None:
    assert category.name == "Смартфоны"
    assert category.description == "Смартфоны для удобства жизни"
    assert category.products == [product]
    assert len(category.products) == 1
    assert isinstance(category.products[0], Product)


def test_category_count_increments() -> None:
    Category("A", "desc", [])
    Category("B", "desc", [])
    assert Category.category_count == 2


def test_product_count_increments() -> None:
    p1 = Product("P1", "d", 1.0, 1)
    p2 = Product("P2", "d", 2.0, 2)
    Category("A", "desc", [p1, p2])
    Category("B", "desc", [])
    assert Category.product_count == 2


def test_counters_accessible_from_instance_and_class(category: Category) -> None:
    assert category.category_count == Category.category_count == 1
    assert category.product_count == Category.product_count == 1


def test_load_from_json() -> None:
    categories = load_from_json("products.json")
    assert len(categories) == 2
    assert Category.category_count == 2
    assert Category.product_count == 4
    assert categories[0].name == "Смартфоны"
    assert len(categories[0].products) == 3
    assert isinstance(categories[0].products[0], Product)


def test_product_repr(product: Product) -> None:
    assert "Samsung Galaxy S23 Ultra" in repr(product)
    assert "180000.0" in repr(product)


def test_category_repr(category: Category) -> None:
    assert "Смартфоны" in repr(category)
    assert "products=1" in repr(category)
