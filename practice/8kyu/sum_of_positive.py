# напиши функцию positive_sum(arr), которая принимает список чисел arr
# и возвращает сумму всех положительных чисел (> 0) в этом списке.
# • Если положительных чисел нет или список пустой ``, функция должна вернуть 0.
# Примеры с Codewars:
# positive_sum([1, -4, 7, 12])   # → 20 (1 + 7 + 12)
# positive_sum([-1, -2, -3, -4]) # → 0
# positive_sum([])               # → 0

# def positive_sum(arr):
#     total = 0
#     for num in arr:
#         if num > 0:
#             total += num
#     return total


def positive_sum(arr):
    return sum(num for num in arr if num > 0)

print(positive_sum([1, -4, 7, 12]))
print(positive_sum([-1, -2, -3, -4]))