# Напиши функцию longest(a1, a2), которая принимает две строки a1 и a2
# (содержащие только строчные латинские буквы) и возвращает новую отсортированную
# строку (от a до z),
# состоящую из уникальных букв, которые встречаются хотя бы в одной из строк a1 или a2.
# Примеры с Codewars:
# python
# longest("xyaabbbccccdefww", "xxxxyyyyabklmopq")  # → "abcdefklmopqwxy"
# longest("abcdefghijklmnopqrstuvwxyz", "abcdefghijklmnopqrstuvwxyz")  # →
# "abcdefghijklmnopqrstuvwxyz"

def longest(a1, a2):
    return ''.join(sorted(set(a1 + a2)))


print(longest("xyaabbbccccdefww", "xxxxyyyyabklmopq"))