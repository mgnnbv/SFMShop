import re


# # ==================
# # УРОК 1: ПЕРЕМЕННЫЕ И СТРОКИ (STR)
# # ==================

# # Решение задачи от тимлида
# company_name = "SFMShop"

# welcome_message = "Добро пожаловать в " + company_name + "!"
# slogan = company_name + " - лучший выбор для покупок"
# email_subject = "Спасибо за покупку в " + company_name

# print(welcome_message)
# print(slogan)
# print(email_subject)

# # Практика: Задание 1 - Форматирование имен пользователей

# raw_name_1 = "ИВАН"
# raw_name_2 = "мария"
# raw_name_3 = "пЕТР"

# print(raw_name_1.capitalize())
# print(raw_name_2.capitalize())
# print(raw_name_3.capitalize())

# # Практика: Задание 2 - Форматирование цены

# price = "1999"

# print(f'от {price} руб')


# # Практика: Задание 3 - Нормализация логина и проверка начала строки

# raw_login = "  Логин: IvanPetrov  "
# login = raw_login.strip().split()

# print(f'Имя пользователя: {login[1]}')
# print(f'Логин начинается с admin: {login[1].startswith('admin')}')



# # ==================
# # УРОК 2: ЧИСЛА (INT, FLOAT)
# # ==================


# # Практика: Задание 1 - Расчет итоговой стоимости заказа
# price_per_item = 1500.0
# quantity = 3
# discount = 0.1

# print(round(price_per_item * quantity * (1 - discount), 2))


# # Практика: Задание 2 - Сдача и купюры
# paid = 5000  # сколько дал покупатель
# cost = 3750  # стоимость заказа

# change = paid - cost
# notes = change // 500
# rest = change % 500

# print("Сдача: " + str(change) + " руб; купюр по 500: " + str(notes) + ", остаток: " + str(rest) + " руб.")

# # ==================
# # УРОК 3: УСЛОВНЫЕ ОПЕРАТОРЫ
# # ==================

# Практика: Задание 1 - Определение размера скидки

# def order_create(price, quauntity, discount):
#     print(f'Исходная сумма: {price * quauntity:.1f} руб.')
#     print(f'Размер скидки: {round((quauntity * price) - (price * (1 - discount) * quauntity), 2)} руб.')
#     print(f'Итоговая стоимость: {round(price * (1 - discount) * quauntity, 2)} руб.')


# # Заказ 1: с обычной скидкой
# order_1_price = 2000.0
# order_1_quantity = 2
# order_1_discount = 0.15

# # Заказ 2: без скидки
# order_2_price = 3000.0
# order_2_quantity = 1
# order_2_discount = 0.0

# # Заказ 3: с большой суммой
# order_3_price = 5000.0
# order_3_quantity = 3
# order_3_discount = 0.2

# print("Заказ 1:")
# print(f'Исходная цена: {order_1_price * order_1_quantity} руб.')
# print(f'Размер скидки: {order_1_price * order_1_quantity * order_1_discount} руб.')
# print(f'Итоговая стоимость: {order_1_price * order_1_quantity * (1 - order_1_discount)} руб.')
# print()

# print("Заказ 2:")
# print(f'Исходная цена: {order_2_price * order_2_quantity} руб.')
# print(f'Размер скидки: {order_2_price * order_2_quantity * order_2_discount} руб.')
# print(f'Итоговая стоимость: {order_2_price * order_2_quantity * (1 - order_2_discount)} руб.')
# print()

# print("Заказ 3:")
# print(f'Исходная цена: {order_3_price * order_3_quantity} руб.')
# print(f'Размер скидки: {order_3_price * order_3_quantity * order_3_discount} руб.')
# print(f'Итоговая стоимость: {order_3_price * order_3_quantity * (1 - order_3_discount)} руб.')
# print()

# order_create(order_1_price, order_1_quantity, order_1_discount)
# order_create(order_2_price, order_2_quantity, order_2_discount)
# order_create(order_3_price, order_3_quantity, order_3_discount)


# ==================
# УРОК 4: СПИСКИ (LIST)
# ==================


# Практика: Задание 1 - Сортировка и поиск цен товаров
# prices = [1500, 2300, 890, 4500, 1200]

# prices.sort()

# print(f'Отсортированные цены: {prices}')
# print(f'Максимальная цена: {max(prices)}')
# print(f'Минимальная цена: {min(prices)}')


# # ==================
# # УРОК 5: Циклы (for, while)
# # ==================


# # Практика: Задание 1 - Поиск товаров с ценой больше 1000
# prices = [500, 1500, 800, 2000, 1200]
# result = []

# for i in prices:
#     if i >= 1000:
#         result.append(i)
        
# print(result)

# # Практика: Задание 2 - Сумма корзины со скидкой
# prices = [500, 1500, 800, 2000, 1200]
# sum = 0

# for i in prices:
#     sum += i
    
# if sum >= 5000:
#     sum = sum - sum * 0.1
#     print(sum)
    
# else: print(sum)    

# # Практика: Задание 3 - Расширенная обработка товаров   
# price_1 = 500
# price_2 = 1500
# price_3 = 800
# price_4 = 2000
# price_5 = 1200

# result = []
# result.append(price_1, price_2, price_3, price_4, price_5)

# for i in result:
#     if i < 1000:
#         result.remove(i)
        
# print(len(result))
# print(max(result))


# ==================
# УРОК 8.5: ОСНОВЫ ИСКЛЮЧЕНИЙ (TRY/EXCEPT)
# ==================

# Практика: Задание 1 - Безопасный расчет стоимости заказа


# def safe_order_total(items):
#     total = 0
#     for item in items:
#         try:
#             total += item['price'] * item['quantity']
#         except KeyError:
#             print(f"Ошибка: отсутствует ключ в товаре {item.get('name', '?')}")
#         except TypeError:
#             print(f"Ошибка в товаре {item.get('name', '?')}: неверный тип данных для расчета")
#     return total


# test_items = [
#     {"name": "Ноутбук", "price": 50000, "quantity": 1},
#     {"name": "Мышь", "price": 1500, "quantity": 2},
#     {"name": "Клавиатура"},
#     {"name": "Монитор", "price": None, "quantity": 1},
#     {"name": "Наушники", "price": 3000, "quantity": 3},
# ]

# result = safe_order_total(test_items)
# print("Общая стоимость: " + str(result))


# Практика: Задание 2 - Валидация данных пользователя


# def validate_user_data(user_data):
#     try:
#         for i in user_data:
#             if not user_data[i]:
#                 raise ValueError(f"Ошибка: поле '{i}' не может быть пустым")
#             if i == "age" and not user_data[i].isdigit():
#                 raise ValueError("Ошибка: возраст должен быть числом")
#             if i == "email" and "@" not in user_data[i]:
#                 raise ValueError("Ошибка: неверный формат email")
#             if i == "phone" and not user_data[i].isdigit():
#                 raise ValueError("Ошибка: номер телефона должен содержать только цифры")
            
#     except Exception as e:
#         print(e)
        
#     return(user_data)
    
    

# # Тестовые данные
# user_1 = {"name": "Иван Петров", "age": "25", "email": "ivan@sfmshop.ru", "phone": "89001234567"}
# user_2 = {"name": "", "age": "молодой", "email": "неверный_email", "phone": "89oo1234567"}

# print("Проверка пользователя 1:")
# result_1 = validate_user_data(user_1)

# print("Проверка пользователя 2:")
# result_2 = validate_user_data(user_2)


# # Практика: Задание 3 - Обработка корзины покупок


# def add_to_cart(cart, name, price, quantity):
#     try:
#         if not name:
#             raise ValueError
#     except ValueError:
#         print('Ошибка: название товара не может быть пустым')
#         return

#     try:
#         price_value = float(price)
#         quantity_value = int(quantity)
#         if price_value <= 0 or quantity_value <= 0:
#             raise ValueError
#     except (ValueError, TypeError):
#         print('Ошибка: цена и количество должны быть положительными')
#         return

#     cart.append({
#         'name': name,
#         'price': price_value,
#         'quantity': quantity_value,
#     })


# def remove_from_cart(cart, index):
#     try:
#         if index < 0 or index >= len(cart):
#             raise IndexError
#         cart.pop(index)
#     except IndexError:
#         print('Ошибка: неверный индекс')


# def get_cart_summary(cart):
#     if not cart:
#         print('Корзина пуста')
#         return

#     total = 0
#     for i, item in enumerate(cart):
#         item_total = item['price'] * item['quantity']
#         total += item_total
#         print(f"{i}. {item['name']}: {item['price']} x {item['quantity']} = {item_total}")

#     print(f'Итого: {total}')


# # Тестирование
# cart = []
# add_to_cart(cart, "Ноутбук", 50000, 1)
# add_to_cart(cart, "Мышь", 1500, 2)
# add_to_cart(cart, "", 3000, 1)
# add_to_cart(cart, "Наушники", -500, 1)
# remove_from_cart(cart, 1)
# remove_from_cart(cart, 10)
# get_cart_summary(cart)


# Практика: Задание 1 - Чтение и запись товаров
# Сначала создай файл data/products.txt с содержимым:

# with open("C:\\Users\\Huawei\\OneDrive\\Рабочий стол\\data\\products.txt", 'r', encoding='utf-8') as file:
#     products = file.readlines()
    
# for i in products:
#     print(f"{i.strip()} - 1000р")
    
    
    
# # Файл src/main.py
# # Практика: Задание 2 - Функция скидки в отдельном модуле
# from discounts import apply_discount

# from src.utils.calculations import calculate_discount, calculate_delivery, calculate_final_price
# from src.utils.validators import age_validate, email_validate

# # ==================
# # УРОК 11: ОБЛАСТИ ВИДИМОСТИ ПЕРЕМЕННЫХ
# # ==================


# # Практика: Задание 1 - Работа с глобальными переменными
# BASE_DELIVERY_COST = 100

# def calculate_order_total(price, quantity):
#     # Используем глобальную константу (читаем, не изменяем)
#     total = price * quantity + BASE_DELIVERY_COST
#     return total


# Практика: Задание 2 - Счётчик обработанных заказов
# processed = 0

# def handle_order():
    
#     global processed
#     processed += 1
    
#     return processed
    
# print(handle_order())
# print(handle_order())
# print(handle_order())


# BASE_DISCOUNT = 0.1
# BASE_DELIVERY_COST = 100

# def create_dicsount_calculator(discount_rate):
#     def calculator(price):
#         return price * (1 - discount_rate)
#     return calculator


# BASE_DISCOUNT = create_dicsount_calculator(BASE_DISCOUNT)
# result = BASE_DISCOUNT(BASE_DELIVERY_COST)

# print(f'Цена доставки сос скидкой - {round(result)} руб ')
    

# ==================
# УРОК 13: РАБОТА С ДАТАМИ И ВРЕМЕНЕМ
# ==================

# Практика: Задание 1 - Работа с датами

# from datetime import datetime

# date = datetime(2026, 5, 1)
# print(date.strftime('%Y-%m-%d'))


# Практика: Задание 2 - Сколько дней до дедлайна
# from datetime import date

# start = date(2026, 12, 1)
# deadline = date(2026, 12, 31)

# days_count = (deadline - start).days
# print(f'{days_count} days')


# Практика: Задание 3
# В файле src/main.py
# from datetime import datetime, timedelta

# def calculate_delivery_date(order_date, delivery_days):
#     delivery_date = order_date + timedelta(days=delivery_days)
#     return delivery_date

# def log_order_creation(order_id, order_time):
#     formatted_time = order_time.strftime("%Y-%m-%d %H:%M:%S")
#     log_message = "Заказ #" + str(order_id) + " создан: " + formatted_time
#     return log_message

# # Использование функций
# order_date = datetime(2024, 1, 15, 10, 0, 0)
# delivery_date = calculate_delivery_date(order_date, 3)
# print("Дата доставки:", delivery_date)

# order_time = datetime(2024, 1, 15, 14, 30, 0)
# log = log_order_creation(123, order_time)
# print(log)


# Практика: Задание 1 - Форматирование информации о товаре

# Практика: Задание 1 - Форматирование информации о товаре


# def format_product_info(name, price, quantity):
#     info = f"Товар: {name}, Цена: {price} руб., Количество: {quantity}"
#     return info

# product_info = format_product_info("Ноутбук", 50000, 10)
# print("Информация о товаре:", product_info)

# products = ["Ноутбук", "Мышь", "Клавиатура"]
# products_string = ", ".join(products)
# print(f"Товары: {products_string}")


# Практика: Задание 2 - Форматирование цены до копеек
# price = 1234.5

# print(f'Цена: {price:.2f}')\
    
    
# ==================
# УРОК 14: РЕГУЛЯРНЫЕ ВЫРАЖЕНИЯ
# ==================
# import re

# def validate_email(email):
#     pattern = r"[^@\s]+@[^@\s]+\.[^@\s]+"
#     result = re.fullmatch(pattern, email)
#     return result

# result = validate_email('invalid')

# if result:
#     print(f'Email {result.group()} валиден: True')

# else:
#     print(f'Email невалиден:  False')


# Практика: Задание 2 - Извлечь все цены из текста
# import re

# text = "Ноутбук 50000, мышь 800, клавиатура 1500"

# prices = re.findall(r"\d+", text)
# print(f"Найдены цены: {prices}")


# class Product:
#     def __init__(self, name, price, quantity):
#         self.name = name
#         self.price = price
#         self.quantity = quantity
        
#     @property
#     def price(self):
#         return self._price
    
#     @price.setter
#     def price(self, value):
#         if value < 0:
#             print("Ошибка: цена не может быть отрицательной")
#             return
#         self._price = value
        

#     def get_total_price(self):
#         return self.price * self.quantity


class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def get_info(self):
        return f"Пользователь: {self.name}, Email: {self.email}"

    def email_authenticate(self):
        if not isinstance(self.email, str):
            return False

        local_part = r"[^@\s.]+(?:\.[^@\s.]+)*"
        domain_label = r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
        pattern = rf"{local_part}@{domain_label}(?:\.{domain_label})+"
        return re.fullmatch(pattern, self.email) is not None


# class Order:
#     def __init__(self, user, products):
#         self.user = user
#         self.products = products

#     def calculate_total(self):
#         total = 0

#         for product in self.products:
#             total += product.get_total_price()

#         return total


# def main():
#     user = User("Иван", "ivan@example.com")
#     laptop = Product("Ноутбук", 50000, 1)
#     mouse = Product("Мышь", 1500, 2)
#     order = Order(user, [laptop, mouse])

#     print(user.get_info())
#     print(f"Общая стоимость заказа: {order.calculate_total()} руб.")


# if __name__ == "__main__":
#     main()



# ==================
# УРОК 18: ОБРАБОТКА ИСКЛЮЧЕНИЙ (TRY/EXCEPT, RAISE)
# ==================

# Практика: Задание 1 - Обработка ошибок деления

# def divide(a, b):
    
#     try:
#         result = a /  b
#     except ZeroDivisionError:
#         print('На ноль делить нельзя')
        
#     except ValueError:
#         print('Неверный тип данных')
    
#     return result

# print(divide(1, 2))


# Практика: Задание 2


# class Warehouse:
#     def __init__(self, remains: dict):
#         self.remains = remains

#     def reserve(self, product, quantity):
#         if quantity <= 0:
#             raise ValueError("Количество должно быть больше нуля")

#         if product not in self.remains:
#             raise KeyError(f"Товар {product} отсутствует на складе")

#         if quantity > self.remains[product]:
#             raise ValueError("Недостаточно товара на складе")

#         self.remains[product] -= quantity
#         return self.remains[product]


# warehouse = Warehouse({"Ноутбук": 5})
# requests = [
#     ("Ноутбук", 3),
#     ("Мышь", 1),
#     ("Ноутбук", 10),
#     ("Ноутбук", 0),
# ]



# ==================
# УРОК 16: ПРИНЦИПЫ ООП
# ==================

# Решение задачи от тимлида - иерархия платежей
# (наследование, инкапсуляция, полиморфизм, абстракция)


# Практика: Задание 1 - Наследование
# class Delivery:
#     def get_description(self):
#         return "Способ доставки"

# class StandardDelivery(Delivery):
#     def get_description(self):
#         return "Стандартная доставка: 3-5 дней"

# class ExpressDelivery(Delivery):
#     def get_description(self):
#         return "Экспресс-доставка: 1 день"

# # Создание объектов
# standard = StandardDelivery()
# express = ExpressDelivery()

# # Вызов методов
# print(standard.get_description())
# print(express.get_description())


# # Практика: Задание 2 - Полиморфизм и инкапсуляция
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self._price = price 
    
#     def final_price(self):
#         return self._price
    
    
    
# class DiscountProduct(Product):
#     def __init__(self, name, price, discount):
#         super().__init__(name, price)
#         self.__discount = discount  # приватный атрибут

#     def final_price(self):
#         return self._price * (1 - self.__discount)
    
    
# class GiftProduct(Product):
#     def final_price(self):
#         return 0


# products = [
#     Product("Кружка", 500),
#     DiscountProduct("Футболка", 1000, 0.2),
#     GiftProduct("Открытка", 300),
# ]

# for product in products:
#     print(product.name + ": " + str(product.final_price()) + " руб.")
    
    

# ==================
# УРОК 19: СОЗДАНИЕ СОБСТВЕННЫХ ИСКЛЮЧЕНИЙ
# ==================

# Используем общие классы проекта при обоих способах запуска файла.
# if __package__:
#     from .models.exceptions import SFMShopException, InsufficientStockError
#     from .models.product import Product
# else:
#     from models.exceptions import SFMShopException, InsufficientStockError
#     from models.product import Product


# def process_order(product, amount):
#     try:
#         product.sell(amount)
#     except InsufficientStockError as error:
#         print(f"Ошибка склада: {error}")
#     except SFMShopException as error:
#         print(f"Ошибка SFMShop: {error}")
#     else:
#         print(
#             f"Заказ: {product.name}, {amount} шт., "
#             f"сумма: {product.price * amount} руб. "
#             f"Остаток: {product.quantity} шт."
#         )


# def main():
#     laptop = Product("Ноутбук", 50000, 10)
#     for amount in (3, 100, -5, 7):
#         process_order(laptop, amount)


# if __name__ == "__main__":
#     main()
