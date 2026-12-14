def es_palindrom(paraula):
    return paraula == paraula[::-1]

paraula = input("Escriu una paraula: ")

if es_palindrom(paraula):
    print("És un palíndrom!")
else:
    print("No és un palíndrom.")
