def input_order():
    order = {}
    print("Введіть товари для цього замовлення (щоб закінчити — введіть 'стоп'):")
    while True:
        product = input("Назва товару: ")
        if product.lower() == "стоп":
            break
        try:
            quantity = int(input("Кількість: "))
        except ValueError:
            print("Помилка! Введіть число для кількості.")
            continue
        order[product] = quantity
    return order

orders = {}
num_orders = int(input("Скільки буде замовлень? "))

for i in range(1, num_orders + 1):
    print(f"\nЗамовлення №{i}")
    orders[i] = input_order()

total_products = {}
for order in orders.values():
    for product, quantity in order.items():
        total_products[product] = total_products.get(product, 0) + quantity

print("\nСумарна кількість замовлених одиниць кожного товару:")
for product, total in total_products.items():
    print(f"{product}: {total}")

product_count_in_orders = {}
for order in orders.values():
    for product in order.keys():
        product_count_in_orders[product] = product_count_in_orders.get(product, 0) + 1

most_common_product = max(product_count_in_orders, key=product_count_in_orders.get)

print("\nТовар, що найчастіше зустрічається в замовленнях:", most_common_product)