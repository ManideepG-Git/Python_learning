""" #This method is using strings 
print("Enter a Number above one digit")

num = int(input())

reverse_str = str(num)[::-1]

reverse_num = int(reverse_str)

print("Number was reversed :",reverse_num) """


#This is mathematical approach
""" num = 12345
reversed_num = 0

# Loop runs until the original number becomes 0
while num > 0:
    # 1. Get the last digit using the remainder operator (%)
    last_digit = num % 10
    
    # 2. Add it to the reversed number (multiply by 10 to shift positions)
    reversed_num = (reversed_num * 10) + last_digit
    
    # 3. Chop off the last digit from the original number using floor division (//)
    num = num // 10

print("Reversed Number:", reversed_num)
 """