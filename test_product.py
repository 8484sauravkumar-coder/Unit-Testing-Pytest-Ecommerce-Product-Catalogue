from product import Product, ProductCatalogue


def test_add_product():
    catalogue = ProductCatalogue()
    product = Product(1, "Laptop", 45000, "Electronics")

    catalogue.add_product(product)

    assert catalogue.get_total_products() == 1


def test_get_all_products():
    catalogue = ProductCatalogue()

    catalogue.add_product(
        Product(1, "Laptop", 45000, "Electronics")
    )
    catalogue.add_product(
        Product(2, "Mobile", 15000, "Electronics")
    )

    assert len(catalogue.get_all_products()) == 2


def test_search_product():
    catalogue = ProductCatalogue()
    catalogue.add_product(
        Product(1, "Laptop", 45000, "Electronics")
    )

    result = catalogue.search_product("Laptop")

    assert result.name == "Laptop"


def test_search_missing_product():
    catalogue = ProductCatalogue()

    result = catalogue.search_product("Tablet")

    assert result is None


def test_total_products():
    catalogue = ProductCatalogue()

    catalogue.add_product(
        Product(1, "Laptop", 45000, "Electronics")
    )
    catalogue.add_product(
        Product(2, "Shoes", 2000, "Fashion")
    )

    assert catalogue.get_total_products() == 2