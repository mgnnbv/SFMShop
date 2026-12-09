from .exceptions import InsufficientStockError, NegativePriceError, InvalidQuantityError


class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        if price < 0:
            raise NegativePriceError("Цена не может быть отрицательной")
        self.price = price
        if quantity < 0:
            raise InvalidQuantityError("Количество не может быть отрицательным")
        self.quantity = quantity

    def __str__(self):
        return "Товар: " + self.name + ", Цена: " + str(self.price) + " руб., Количество: " + str(self.quantity)

    def __repr__(self):
        return "Product('" + self.name + "', " + str(self.price) + ", " + str(self.quantity) + ")"

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __eq__(self, other):
        if not isinstance(other, Product):
            return False
        return self.name == other.name and self.price == other.price

    def check_stock(self, amount=1):
        if amount < 0:
            raise InvalidQuantityError("Количество не может быть отрицательным")
        return self.quantity >= amount

    def update_stock(self, new_quantity):
        if new_quantity < 0:
            raise InvalidQuantityError("Количество не может быть отрицательным")
        self.quantity = new_quantity

    def sell(self, amount):
        if amount <= 0:
            raise InvalidQuantityError("Количество должно быть больше нуля")
        if not self.check_stock(amount):
            raise InsufficientStockError(
                f"Товара недостаточно. На складе: {self.quantity}, требуется: {amount}"
            )
        self.update_stock(self.quantity - amount)

    def get_total_price(self):
        return self.price * self.quantity
