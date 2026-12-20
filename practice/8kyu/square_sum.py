# напиши функцию square_sum(numbers), которая принимает список чисел numbers,
# возводит каждое число в квадрат и возвращает сумму всех полученных квадратов.
# • Если передан пустой список ``, функция должна вернуть 0.
# Примеры с Codewars:
# python
# square_sum([1, 2, 2])     # → 9  (1² + 2² + 2² = 1 + 4 + 4 = 9)
# square_sum([0, 3, 4, 5])  # → 50 (0 + 9 + 16 + 25 = 50)
# square_sum([])            # → 0

def square_sum(numbers):
    return sum(num ** 2 for num in numbers)

print(square_sum([1, 2, 2]))
print(square_sum([0, 3, 4, 5]))