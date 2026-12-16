def llegir_llista():
    # Prec: -
    # Post: Retorna una llista d'entrades fins a una línia buida
    l = []
    while True:
        e = input("")
        if e == "":
            break
        l.append(e)
    return l


def paraula_mes_llarga(l):
    # Prec: Donada una llista
    # Post: Retorna la paraula més llarga
    llarga = ""
    for e in l:
        if len(e) > len(llarga):
            llarga = e
    return llarga


# Programa principal
l = llegir_llista()
print("{}".format(paraula_mes_llarga(l)))