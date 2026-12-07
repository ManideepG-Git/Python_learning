
def add(num1, *num2):
    print(num1)
    print(num2)

    sum = num1
    for i in num2:
        sum+=i

    return sum

a=add(5,4,5,3)
print(a)
