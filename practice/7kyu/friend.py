# напиши функцию friend(x), которая принимает список имён x (строк) и возвращает
# новый список, в котором оставлены только имена из ровно 4 букв (с сохранением
# исходного порядка).
# Примеры с Codewars:
# friend(["Ryan", "Kieran", "Jason", "Yous"])  # → ["Ryan", "Yous"]
# friend(["Peter", "Stephen", "Joe"])          # → []
# friend(["Ryan", "Jimmy", "123", "4", "Cool Man"])  # → ["Ryan"]

def friend(x):
    return [name for name in x if len(name) == 4]

print(friend(["Ryan", "Kieran", "Jason", "Yous"]))
print(friend(["Peter", "Stephen", "Joe"]))