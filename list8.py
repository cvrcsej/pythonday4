import statistics 
list = [10, 2, 5, 1, 89]
avg = statistics.mean(list)
print(avg)
list = [list[x] for x in range(len(list)) if avg < list[x]]
print(list)