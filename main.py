from classes import Product, Discount, Order, Customer  

'''Тестовый код для интернет магазина'''

def main():
    # 1. Создаем продукты
    product1 = Product("Ноутбук", 50000)
    product2 = Product("Мышь", 1500)
    product3 = Product("Клавиатура", 3000)
    
    # 2. Создаем скидки
    summer_discount = Discount("Летняя распродажа", 15)
    promo_discount = Discount("Промокод BLACKFRIDAY", 30)
    
    # 3. Создаем заказы
    order1 = Order([product1, product2])  # без скидки
    order2 = Order([product2, product3], summer_discount)  # со скидкой 15%
    order3 = Order([product1, product3], promo_discount)  # со скидкой 30%
    
    print("=== СОЗДАННЫЕ ЗАКАЗЫ ===")
    print(order1)
    print("\n" + str(order2))
    print("\n" + str(order3))
    print()
    
    # 4. Создаем клиентов и добавляем заказы
    customer1 = Customer("Иван Петров")
    customer2 = Customer("Мария Сидорова")
    
    customer1.add_order(order1)
    customer1.add_order(order2)
    customer2.add_order(order3)
    
    # 5. Выводим информацию о клиентах
    print("=== ИНФОРМАЦИЯ О КЛИЕНТАХ ===")
    print(customer1)
    print(customer2)
    print()
    
    # 6. Общая статистика через методы класса Order
    print("=== ОБЩАЯ СТАТИСТИКА ===")
    print(Order.get_statistics())
    print()

if __name__ == "__main__":
    main()