# напиши функцию remove_char(s), которая принимает строку s (длиной не меньше 2
# символов)
# и возвращает новую строку без первого и последнего символов.
# Примеры с Codewars:
# python
# remove_char("eloquent")  # → "loquen"
# remove_char("country")   # → "ountr"
# remove_char("person")    # → "erso"
# remove_char("ab")        # → ""

def remove_char(s):
    return s[1:-1]


print(remove_char("eloquent"))