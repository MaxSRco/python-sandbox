# напиши функцию reverse_words(s), которая принимает строку со словами, разделёнными пробелами,
# и возвращает новую строку, где слова идут в обратном порядке
# (сами буквы внутри слов переворачивать не нужно!).
# Примеры с Codewars:
# python
# reverse_words("The greatest victory is that which requires no battle")
# # → "battle no requires which that is victory greatest The"
#
# reverse_words("hello world!")
# # → "world! hello"

def reverse_words(s):
    return ' '.join(s.split()[::-1])

print(reverse_words("The greatest victory is that which requires no battle"))