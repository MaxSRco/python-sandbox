# Напиши функцию find_needle(haystack), которая принимает список haystack («стог сена»)
# из разных случайных элементов, среди которых гарантированно есть одна строка "needle" («иголка»).
# Функция должна найти позицию (индекс) строки "needle" и вернуть фразу:
# "found the needle at position <индекс>"
# Пример с Codewars:
# python
# find_needle(["hay", "junk", "hay", "hay", "moreJunk", "needle", "randomJunk"])
# # → "found the needle at position 5"

def find_needle(haystack, target='needle'):
    return f'found the {target} at position {haystack.index(target)}'

print(find_needle(["hay", "junk", "hay", "hay", "moreJunk", "needle", "randomJunk"]))