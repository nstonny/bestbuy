class Store:

    def __init__(self, products):
        self.list_of_products = products

    def add_product(self, product):
        self.list_of_products.append(product)

    def remove_product(self, product):
        self.list_of_products.remove(product)

    def get_total_quantity(self):
        total_quantity = 0
        for product in self.list_of_products:
            total_quantity += product.get_quantity()
        return total_quantity

    def get_all_products(self):

        list_of_active_products = []
        for product in self.list_of_products:
            if product.is_active():
                list_of_active_products.append(product)
        return list_of_active_products

    def order(self, list_of_products_to_buy):
        total_price = 0
        for product, quantity in list_of_products_to_buy:
            if product not in self.list_of_products:
                raise Exception("Product not available in store")
            total_price += product.buy(quantity)
        return total_price



