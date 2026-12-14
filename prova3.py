x = input("Intro la paraula: ")
if x == x[::-1]:
    print("És un palíndrom")
else:
    print("No és un palíndrom")



sum_a = 0
sum_m = 0
sum_altres = 0

for c in x:
    if c=="a":
        sum_a = sum_a+1
    elif c=="m":
        sum_m = sum_m+1
    else:
        sum_altres = sum_altres+1
print("La paraula {} té {} 'as' {} 'ms' i {} altres".format(x, str(sum_a), str(sum_m), str(sum_altres)))