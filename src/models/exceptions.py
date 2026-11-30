class SFMShopException(Exception):
    """Базовое исключение для проекта SFMShop"""
    pass


class InsufficientStockError(SFMShopException):
    """Товара недостаточно на складе"""
    pass


class InvalidOrderError(SFMShopException):
    """Заказ невалиден"""
    pass

class InvalidQuantityError(SFMShopException):
    '''Количество товара не может быть меньше либо равно 0'''
    pass
    
class NegativePriceError(SFMShopException):
    '''Цена не может быть отрицательной'''
    pass
