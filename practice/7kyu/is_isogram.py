# напиши функцию is_isogram(string), которая принимает слово string и проверяет,
# является ли оно изограммой — словом, в котором ни одна буква не повторяется (
# независимо от регистра: 'A' и 'a' считаются одной и той же буквой; пустая строка ""
# считается изограммой и возвращает True).
# Примеры с Codewars:
# is_isogram("Dermatoglyphics")  # → True  (все 15 букв уникальны)
# is_isogram("isogram")          # → True
# is_isogram("aba")              # → False (буква 'a' повторяется)
# is_isogram("moOse")            # → False ('o' и 'O' — одна и та же буква)
# is_isogram("")                 # → True

def is_isogram(string):
    return len(set(string.lower())) == len(string)

print(is_isogram("Dermatoglyphics"))