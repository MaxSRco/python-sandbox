# Напиши функцию find_short(s), которая принимает непустую строку слов s, разделённых
# пробелами, и возвращает длину самого короткого слова в этой строке (целое число).
# Примеры с Codewars:
# python
# find_short("bitcoin take over the world maybe who knows perhaps")                # → 3
# find_short("turns out random test cases are easier than writing out basic ones") # → 3
# find_short("Let's travel abroad shall we")                                     # → 2

def find_short(s):
    return min(len(word) for word in s.split())


print(find_short("bitcoin take over the world maybe who knows perhaps"))
print(find_short("turns out random test cases are easier than writing out basic ones"))
print(find_short("Let's travel abroad shall we"))