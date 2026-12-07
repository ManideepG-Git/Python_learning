
num = int(input("Enter the number :"))
original = num
reverse = 0

while num > 0:
    last_digit = num % 10
    reverse = (reverse * 10)+last_digit
    num //=10

print("After reversing a number given :",reverse)

if original == reverse:
    print("This is a palindrome Number ")
else:
    print("This is not a Palindrom Number")
