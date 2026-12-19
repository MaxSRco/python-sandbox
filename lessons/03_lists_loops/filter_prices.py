# Напиши функцию get_discounted_prices(prices, max_price), которая принимает:
# • prices — список цен товаров (например, [500, 1200, 300, 2500, 800])
# • max_price — максимальный бюджет (число, например, 1000)
# Что должна сделать функция:
# 1. Создать пустой список для результата (result = []).
# 2. Пройтись циклом for по всем ценам в списке prices.
# 3. Если цена не превышает max_price (price <= max_price), применить к ней скидку
# 10% (price * 0.9)
# и добавить новую цену в список result с помощью метода .append(...).
# 4. После окончания цикла (без отступа от цикла, на уровне for) вернуть итоговый
# список result через return.
# Примеры для проверки через print(...) внизу файла:
# python
# print(get_discounted_prices([500, 1200, 300, 2500, 800], 1000))  # → [450.0, 270.0,
# 720.0]
# print(get_discounted_prices([2000, 3000], 1000))                 # → []

def get_discounted_prices(prices, max_price):
    result = []
    for price in prices:
        if price <= max_price:
            price = 0.9 * price
            result.append(price)
    return result


print(get_discounted_prices([500, 1200, 300, 2500, 800], 1000))