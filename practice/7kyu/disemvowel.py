# напиши функцию disemvowel(string_), которая принимает строку string_ и возвращает
# новую строку, из которой удалены все гласные буквы (a, e, i, o, u — как строчные,
# так и заглавные; буква y гласной здесь не считается).
# (Эта задача идеально закрепляет прошлый приём с проверкой in 'aeiou' и связывает
# его с ''.join(...) и not in!)
# Примеры с Codewars:
# disemvowel("This website is for losers LOL!")  # → "Ths wbst s fr lsrs LL!"
# disemvowel("No offense but,\nYour writing is among the worst I've ever read")
# # → "N ffns bt,\nYr wrtng s mng th wrst 'v vr rd"

def disemvowel(string_):
    return ''.join(ch for ch in string_ if ch.lower() not in 'aeiou')


print(disemvowel("This website is for losers LOL!"))
print(disemvowel("No offense but,\nYour writing is among the worst I've ever read"))