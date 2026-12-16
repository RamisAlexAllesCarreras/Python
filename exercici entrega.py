n=int(input("Introdueix un nombre: "))
l=list()
for i in range(n):
    l.append(input("Introdueix una paraula: "))
ll = list()
for e in l:
    aux = len(e)
    ll.append(aux)
    print("La paraula {} té una longitud de {}".format(e, aux))
nparells = 0
nsenars = 0
for e in ll:
    if e % 2 == 0:
        nparells = nparells +1
    else:
        nsenars = nsenars +1
print("Hi ha {} parells i {} senars.".format(nparells, nsenars))
for e in l:
    if 'a' in e:
        print(e)
c=set(l)
if len(l)==len(c):
    print(" No hi ha cap paraula repetida.")
else:
    lr=list()
    for e in l:
        if l.count(e)>1 and e not in lr:
            lr.append(e)
    print(lr)