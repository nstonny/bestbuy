class Product:

    def __init__(self, name, price, quantity):
        if name == "":
            raise Exception("Product name cannot be empty")
        if price <= 0:
            raise Exception("Product price can not be zero or negative")
        if quantity < 0:
            raise Exception("Product quantity can not be negative")

        self.name = name
        self.price = price
        self.quantity = quantity
        self.active = True

    def get_quantity(self):
        return self.quantity

    def set_quantity(self, quantity):
        if quantity < 0:
            raise Exception("Quantity can not be negative")
        self.quantity = quantity
        if self.quantity == 0:
            self.deactivate()

    def is_active(self):
        return self.active

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def show(self):
        return f"{self.name}, Price: {self.price}, Quantity: {self.quantity}"

    def buy(self, quantity):
        if not self.active:
            raise Exception("This product is not active")
        if quantity <= 0:
            raise Exception("Quantity must be positive")
        if quantity > self.quantity:
            raise Exception("Not enough quantity available")

        self.set_quantity(self.quantity-quantity)
        return quantity * self.price

