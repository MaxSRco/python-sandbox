# напиши функцию accum(s), которая принимает строку s (состоящую только из латинских
# букв a–z и A–Z) и возвращает новую строку по правилу, показанному в примерах ниже.
# Примеры с Codewars:
# accum("abcd")     # → "A-Bb-Ccc-Dddd"
# accum("RqaEzty")  # → "R-Qq-Aaa-Eeee-Zzzzz-Tttttt-Yyyyyyy"
# accum("cwAt")     # → "C-Ww-Aaa-Tttt"

def accum(s):
    return '-'.join((index * el).capitalize() for index, el in enumerate(s, 1))


print(accum("abcd"))
print(accum("RqaEzty"))