# Напиши функцию abbrev_name(name), которая принимает строку из двух слов,
# разделённых одним пробелом,
# и возвращает инициалы в верхнем регистре, разделённые точкой.
# Примеры с Codewars:
# python
# abbrev_name("Sam Harris")      # → "S.H"
# abbrev_name("patrick feeney")  # → "P.F"
# abbrev_name("Evan Cole")       # → "E.C"

def abbrev_name(name):
    return '.'.join([word[0].upper() for word in name.split()])

print(abbrev_name("patrick feeney"))