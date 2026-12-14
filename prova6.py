l=[1, 2, [2, 3], "Hola"]
l[3]= "Hala"
#print(l[::-1])
for e in l:
    print(e)
for i in range(len(l)):
    print(l[i])
for i,e in enumerate(l):
    if e == 1 or e == "1":
        l[i] = "a"
    if e == 2 or e == "2":
        l[i] = "b"
    print("La posició {} té el valor {}".format(i, e))
