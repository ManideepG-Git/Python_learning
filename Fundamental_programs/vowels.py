
word = str(input("Enter any word to count how many vowels are present :")).lower()
count = 0

for char in word:
    if char in 'aeiou':
        count += 1

print("vowels :",count)