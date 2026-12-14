cadena= input("Ingrese una cadena: ")
paraula= input("Ingrese la lletra que vol mirar si hi és: ")
if paraula in cadena:
    print("La lletra {} està a la cadena {}".format(paraula, cadena))
else:
    print("La lletra {} no està a la cadena {}".format(paraula, cadena))