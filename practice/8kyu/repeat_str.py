# напиши функцию repeat_str(repeat, string), которая принимает целое неотрицательное
# число repeat
# и строку string, а возвращает новую строку, в которой string повторена ровно repeat
# раз подряд.
# Примеры с Codewars:
# python
# repeat_str(6, "I")      # → "IIIIII"
# repeat_str(5, "Hello")  # → "HelloHelloHelloHelloHello"
# repeat_str(0, "abc")    # → ""


def repeat_str(repeat, string):
    return string * repeat

print(repeat_str(5, "Hello"))