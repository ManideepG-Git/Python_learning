
nums = [10,20,30,50,40,20,10,60,50]
result = []

for n in nums:
    if n not in result:
        result.append(n)

print(result)
