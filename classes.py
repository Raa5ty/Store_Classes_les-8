'''Классы для интернет магазина'''

class Product:
    '''Класс карточки товара.
    Принимает аргументы:
    name - название товара
    price - цена товара
    '''
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price
        

    def __str__(self)->str:
        return f'{self.name} - {self.price} руб.'

class Discount:
    '''Discount - класс для применения скидок.'''
 
    @staticmethod
    def seasonal_discount(price: float) -> float:
        '''Сезонная скидка 10% на все товары.'''
        return price * 0.9
    
    @staticmethod
    def promo_discount(price: float, promo_code: str) -> float:
        '''Скидка по промокоду'''
        discounts = {
            'SAVE10': 0.9,
            'SAVE20': 0.8,
            'BLACKFRIDAY': 0.7
        }
        return price * discounts.get(promo_code, 1.0)
    
    @staticmethod
    def apply_discount(price: float, discount_percent: float) -> float:
        '''Общий метод для расчета цены со скидкой'''
        return price * (1 - discount_percent / 100)
    
    def __init__(self, description: str, discount_percent: float):
        self.description = description
        self.discount_percent = discount_percent
    
    def __str__(self):
        return f'Скидка: {self.description}, {self.discount_percent}%'
    
class Order:
    '''Класс заказа.'''
    _total_orders = 0  # Общее количество заказов для всех клиентов
    _total_amount = 0   # Общая сумма всех заказов
    
    
    def __init__(self, products: list, discount: Discount = None):
        self.products = products
        self.discount = discount
        self._original_price = sum(product.price for product in products)
        self._final_price = self._calculate_final_price()
        
        # Обновляем статическую статистику
        Order._total_orders += 1
        Order._total_amount += self._final_price
    
    def _calculate_final_price(self):
        '''Подсчет суммы заказа со скидкой'''
        if self.discount:
            return Discount.apply_discount(self._original_price, self.discount.discount_percent)
        return self._original_price 

    @property
    def total_price(self):
        return self._final_price
    
    @classmethod
    def get_total_orders(cls):
        '''Метод класса для получения общего количества заказов'''
        return cls._total_orders
    
    @classmethod
    def get_total_amount(cls):
        '''Метод класса для получения общей суммы всех заказов'''
        return cls._total_amount
    
    @classmethod
    def get_statistics(cls):
        '''Метод класса для получения статистики'''
        return f'Всего заказов: {cls._total_orders}, общая сумма: {cls._total_amount} руб.'
    
    def __str__(self):
        products_str = "\n  ".join(str(p) for p in self.products)
        result = f'Заказ на сумму: {self._original_price} руб.'
        if self.discount:
            result += f'\nПрименена скидка: {self.discount}'
            result += f'\nИтоговая сумма: {self._final_price} руб.'
        result += f'\nТовары:\n  {products_str}'
        return result
    
    def __repr__(self):
        return f"Order({self.products}, {self.discount})"
    
class Customer:
    '''Класс клиента'''
    
    def __init__(self, name: str):
        self.name = name
        self.orders = []
    
    def add_order(self, order: Order):
        '''Метод добавления заказа клиенту'''
        self.orders.append(order)
    
    def get_total_spent(self):
        '''Подсчет общей суммы покупок клиента'''
        return sum(order.total_price for order in self.orders)
    
    def get_orders_count(self):
        '''Подсчет количества заказов клиента'''
        return len(self.orders)
    
    def __str__(self):
        return (f'Клиент: {self.name}, '
                f'заказов: {self.get_orders_count()}, '
                f'потрачено: {self.get_total_spent()} руб.')
    
    def __repr__(self):
        return f"Customer('{self.name}')"
    
# Демонстрация работы:
if __name__ == '__main__':
    pass