l = [1,2,3,4]

for i in range(len(l)):
    l[i] = l[i] * l[i]
print(l)

l1 = [1,2,3,4]
l1 = [x * x for x in l1]
print(l1)