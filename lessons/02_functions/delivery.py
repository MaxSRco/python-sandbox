# Создай в папке lessons/02_functions новый файл delivery.py и напиши функцию
# calculate_delivery(order_amount, is_vip, distance_km), которая принимает три
# параметра:
# • order_amount — сумма заказа в рублях (число)
# • is_vip — является ли клиент VIP-покупателем (True или False)
# • distance_km — расстояние доставки в километрах (число)
# Правила расчёта стоимости доставки (функция должна вернуть итоговую цену доставки
# через return):
# 1. Если клиент VIP (is_vip == True, в Python можно писать просто if is_vip:)
#    И расстояние не больше 50 км (distance_km <= 50) — доставка бесплатная (0).
# 2. Если сумма заказа от 5000 рублей и выше (order_amount >= 5000)
#    И расстояние не больше 20 км (distance_km <= 20) — доставка тоже бесплатная (0).
# 3. Во всех остальных случаях базовая цена доставки составляет 300 рублей
#    плюс по 15 рублей за каждый километр пути (300 + distance_km * 15).
# Примеры для проверки через print(...) внизу файла:
# python
# print(calculate_delivery(1000, True, 30))   # → 0 (VIP и <= 50 км)
# print(calculate_delivery(6000, False, 15))  # → 0 (заказ >= 5000 и <= 20 км)
# print(calculate_delivery(2000, False, 10))  # → 450 (300 + 10 * 15)
# print(calculate_delivery(10000, True, 60))  # → 1200 (далеко, ни одно льготное
# условие не сработало)


def calculate_delivery(order_amount, is_vip, distance_km):
    if is_vip and distance_km <= 50:
        return 0
    elif order_amount >= 5000 and distance_km <= 20:
        return 0
    else:
        return 300 + distance_km * 15

print(calculate_delivery(1000, True, 30))
print(calculate_delivery(6000, False, 15))
print(calculate_delivery(2000, False, 10))
print(calculate_delivery(10000, True, 60))