# Напиши функцию digitize(n), которая принимает неотрицательное целое число n и возвращает
# список его цифр в обратном порядке (каждая цифра должна быть именно числом int, а не строкой!).
# Примеры с Codewars:
# python
# digitize(35231)  # → [1, 3, 2, 5, 3]
# digitize(0)      # → [0]


def digitize(number):
    return [int(digit) for digit in str(number)[::-1]]

print(digitize(35231))