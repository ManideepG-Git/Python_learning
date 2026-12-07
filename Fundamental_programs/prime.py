print("checking whether the number is prime or not")

num = int(input("Enter the number : "))
is_prime = True

if num <=1:
    is_prime = False

else:

    for i in range(2, num):
     if num % i == 0:
        is_prime = False
        break

if is_prime:
    print("The number is prime")
else:
    print("The number is not prime")


