# напиши функцию find_smallest_int(arr), которая принимает непустой список целых чисел arr
# и возвращает самое маленькое число в этом списке.
# Примеры с Codewars:
# find_smallest_int([34, 15, 88, 2])      # → 2
# find_smallest_int([34, -345, -1, 100])  # → -345

def find_smallest_int(arr):
    return min(arr)

print(find_smallest_int([34, -345, -1, 100]))