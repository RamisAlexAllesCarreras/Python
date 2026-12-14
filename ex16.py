def gran_de_tres(num1, num2, num3):
    if num1 > num2 and num1 > num3:
        return f"{num1} és més gran que {num2} i {num3}"
    elif num2 > num1 and num2 > num3:
        return f"{num2} és més gran que {num1} i {num3}"
    elif num3 > num1 and num3 > num2:
        return f"{num3} és més gran que {num1} i {num2}"
    else:
        return "Hi ha dos o més nombres iguals que són els més grans"



num1 = int(input("Escriu el primer nombre: "))
num2 = int(input("Escriu el segon nombre: "))
num3 = int(input("Escriu el tercer nombre: "))


print(gran_de_tres(num1, num2, num3))



print(gran_de_tres(10, 5, 3))
print(gran_de_tres(2, 8, 4))
print(gran_de_tres(1, 3, 9))
print(gran_de_tres(7, 7, 2))
