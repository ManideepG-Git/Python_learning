import sys

print("Enter the number for the factorial!")

num = int(input("Num :"))
fact = 1

if num < 0:
    print("Enter the positive Values")
    sys.exit()

else:
    for i in range(1,num+1):
        fact *= i
        
print("factorial:",fact)


# print(f"factorial of {num}! is :",fact)