class Product:
    def __init__(self, product_id, name, price, category):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.category = category


class ProductCatalogue:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def get_all_products(self):
        return self.products

    def search_product(self, name):
        for product in self.products:
            if product.name.lower() == name.lower():
                return product
        return None

    def get_total_products(self):
        return len(self.products)