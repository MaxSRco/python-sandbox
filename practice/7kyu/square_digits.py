# напиши функцию square_digits(num), которая принимает целое число num, возводит
# каждую его цифру в квадрат, склеивает результаты подряд и возвращает итоговое целое
# число (int).
# Примеры с Codewars:
# square_digits(9119)  # → 811181  (9²=81, 1²=1, 1²=1, 9²=81 → "81" + "1" + "1" +
# "81" → 811181)
# square_digits(765)   # → 493625  (7²=49, 6²=36, 5²=25 → 493625)
# square_digits(0)     # → 0

def square_digits(num):
    return int(''.join(str(int(digit) ** 2) for digit in str(num)))

print(square_digits(9119))
print(square_digits(765))