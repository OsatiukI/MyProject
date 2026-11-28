class Product:
    def __init__(self, name, price, quantity, category):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Название товара не может быть пустым!")
        self.__name = value

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Цена не может быть отрицательной!")
        self.__price = value

    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("Количество не может быть отрицательным!")
        self.__quantity = value

    @property
    def category(self):
        return self.__category

    @category.setter
    def category(self, value):
        allowed_categories = ["Electronics", "Clothing", "Food", "Other"]
        if value not in allowed_categories:
            raise ValueError("Недопустимая категория товара!")
        self.__category = value

    def increase_stock(self, amount):
        if amount <= 0:
            print("Ошибка: количество должно быть больше нуля!")
            return
        self.quantity += amount
        print(f"Количество товара увеличено на {amount}.")

    def decrease_stock(self, amount):
        if amount <= 0:
            print("Ошибка: количество должно быть больше нуля!")
            return
        if amount > self.quantity:
            print("Ошибка: недостаточно товара на складе!")
            return
        self.quantity -= amount
        print(f"Количество товара уменьшено на {amount}.")

    def calculate_total_value(self):
        return self.price * self.quantity

    def __str__(self):
        return (
            f"Товар: {self.name}\n"
            f"Цена: {self.price}\n"
            f"Количество: {self.quantity}\n"
            f"Категория: {self.category}\n"
            f"Общая стоимость: {self.calculate_total_value()}"
        )

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return (
                self.name == other.name
                and self.price == other.price
                and self.category == other.category
        )

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __add__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        if (self.name != other.name or self.category != other.category):
            raise ValueError("Можно объединять только одинаковые товары!")
        self.quantity += other.quantity
        return self

    def __mul__(self, multiplier):
        if not isinstance(multiplier, int) or multiplier <= 0:
            raise ValueError("Множитель должен быть положительным целым числом!")
        self.quantity *= multiplier
        return self