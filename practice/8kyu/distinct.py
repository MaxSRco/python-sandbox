# Напиши функцию distinct(seq), которая принимает список чисел seq и возвращает новый список без дубликатов,
# сохраняя исходный порядок элементов.
# Примеры с Codewars:
# python
# distinct([1, 1, 2])           # → [1, 2]
# distinct([1, 2, 1, 1, 3, 2])  # → [1, 2, 3]
# distinct([])                  # → []

def distinct(seq):
    return list(dict.fromkeys(seq))

print(distinct([1, 2, 1, 1, 3, 2]))