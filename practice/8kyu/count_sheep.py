# напиши функцию count_sheeps(sheep), которая принимает список логических значений
# (True / False, иногда в списке также могут встречаться None) и возвращает количество овец,
# которые на месте (то есть сколько раз в списке встречается значение True).
# Примеры с Codewars:
# python
# count_sheeps([True,  True,  True,  False,
#     True,  True,  True,  True ,
#     True,  False, True,  False,
#     True,  False, False, True ,
#     True,  True,  True,  True ,
#     False, False, True,  True])  # → 17
# count_sheeps([])                           # → 0
# count_sheeps([False, None, False])         # → 0


def count_sheeps(sheep):
    return sheep.count(True)

print(count_sheeps([True,  True,  True,  False,
    True,  True,  True,  True ,
    True,  False, True,  False,
    True,  False, False, True ,
    True,  True,  True,  True ,
    False, False, True,  True]))
print(count_sheeps([False, None, False]))