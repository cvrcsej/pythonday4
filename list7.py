def fun(number):
    num_str = str(number)
    count = 0
    for i in range(len(num_str)):
        cur = int(num_str[i])
        rem_sum = sum((int(num_str[j])) for j in range(len(num_str)) if j != i)
        if cur > rem_sum:
            count += 1
    print(count)

number = int(input(": "))
fun(number)