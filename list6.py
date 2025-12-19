''' l = [37, 10, 20, 30 ,40, 11]
print(max(l))
print(min(l)) '''

#list comprehensio 

l = [12, 4, 2 ,7, 5, 3]
l = [l[x] for x in range(len(l)) if x % 2 == 0]
print(l)