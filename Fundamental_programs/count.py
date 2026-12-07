
print('Enter the number to count how many digits are there in it...')

num = int(input("Enter the number :"))
print("user entered number is :",num)
count = 0

while num>0:
    count+=1
    num //= 10

print("no of count of digits in number : ",count)