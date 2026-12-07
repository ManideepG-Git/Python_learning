
numbers = [10,20,50,60,70,50,60]

largest = sorted(set(numbers))

print(largest)

if len(largest)>=2:
    print("second largest number is : ",largest[-2])
else:
    print("No second largest number")

