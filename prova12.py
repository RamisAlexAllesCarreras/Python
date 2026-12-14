l=list()
for i in range (10):
  l.append(int(input("Número: ")))

r=list()
for i,e in enumerate (l):
  if l.count(l[i]) > 1:
      r.append(i)
print(r)
  



"""
l=list()
l.append(3) #afegir elements 
l.extend([1,3,5]) # pot afegir elements a les llistes
print(l)
m=list()
m.extend([2,4,6])
l.insert(2,20)
l[len(l)-2:]=[4,4] #len, vol dir la longitud i demana q canvii els dos ultims dos nombres els canvii.
print(l)

#del a[2] aixo indica quina posició volem eliminar
x = [1,2,3,4,5]
del x[0]
print(x)
x.remove(2) #això borra l'element
x.pop () # serveix per borrar el darrer
print(x)
x.pop(1) # serveix per borrar l'element de la posició 1
print(x)

"""