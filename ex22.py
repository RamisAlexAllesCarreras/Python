def superposicio(llista1, llista2):
    for element in llista1:
        if element in llista2:
            return True
    return False

llista1 = input("Escriu els elements de la primera llista: ").split()
llista2 = input("Escriu els elements de la segona llista: ").split()

if superposicio(llista1, llista2):
    print("Hi ha elements en comú.")
else:
    print("No hi ha elements en comú.")
