# Напиши функцию get_even_squares(numbers), которая принимает список целых чисел numbers
# и в одну строчку через list comprehension возвращает новый список,
# состоящий из квадратов (num ** 2 или num * num) только чётных чисел (num % 2 == 0)
# из исходного списка.
# Примеры для проверки через print(...):
# python
# print(get_even_squares([1, 2, 3, 4, 5, 6]))  # → [4, 16, 36]
# print(get_even_squares([1, 3, 5]))           # → []

def get_even_squares(numbers):
    return [num * num for num in numbers if num % 2 == 0]


print(get_even_squares([1, 2, 3, 4, 5, 6]))
print(get_even_squares([1, 3, 5]))