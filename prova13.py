l=list()
i=0
while i<10:
    l.append(int(input("Enter a number: ")))
    i=i+1
l2=list()
i=0
while i<10:
    if l[i]%2==1:
        l2.append(l[i])
    i=i+1
print(l)
print(l2)