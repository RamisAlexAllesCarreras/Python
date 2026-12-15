def sumar_llista(llista):
    suma = 0
    for num in llista:
        suma += num
    return suma


def multiplicar_llista(llista):
    producte = 1
    for num in llista:
        producte *= num
    return producte


# Proves amb diferents exemples
print(sumar_llista([1, 2, 3, 4]))       # 10
print(sumar_llista([5, 10, 15]))       # 30
print(sumar_llista([]))                 # 0

print(multiplicar_llista([1, 2, 3, 4])) # 24
print(multiplicar_llista([2, 3, 5]))   # 30
print(multiplicar_llista([]))           # 1