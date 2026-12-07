
def fact(num):
    factorial = 0
    if num == 0 or num ==  1:
        return 1

    factorial= num * fact(num-1)
    return factorial

print(fact(5))