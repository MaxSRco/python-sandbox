# Напиши функцию get_count(sentence), которая принимает строку sentence (из строчных
# латинских букв и пробелов) и возвращает количество гласных букв (a, e, i, o, u)
# в этой строке.
# Примеры с Codewars:
# python
# get_count("abracadabra")  # → 5
# get_count("pear tree")    # → 4
# get_count("bcdfgh")       # → 0

def get_count(sentence):
    return sum(1 for char in sentence if char in 'aeiou')


print(get_count("abracadabra"))
print(get_count("pear tree"))