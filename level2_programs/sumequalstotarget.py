
nums = [10,20,60,50,10]
target = 110

for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i]+nums[j]==target:
            print(nums[i],nums[j])
        
