# Напиши функцию xo(s), которая принимает строку s и проверяет, содержит ли она
# одинаковое количество букв 'x' и 'o' (независимо от регистра).
# • Функция должна возвращать логическое значение (True или False).
# • Строка может содержать любые символы. Если ни 'x', ни 'o' в строке нет, функция
# должна вернуть True.
# Примеры с Codewars:
# python
# xo("ooxx")     # → True
# xo("xooxx")    # → False
# xo("ooxXm")    # → True
# xo("zpzpzpp")  # → True
# xo("zzoo")     # → False

# def xo(s):
#     sumo = sum(1 for el in s if el.lower() == 'o')
#     sumx = sum(1 for el in s if el.lower() == 'x')
#     return sumo==sumx

def xo(s):
    s = s.lower()
    return s.count('x') == s.count('o')


print(xo("zpzpzpp"))
print(xo("ooxx"))
print(xo("xooxx"))
print(xo("zzoo"))
print(xo("abab"))