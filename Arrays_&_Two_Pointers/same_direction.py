def same_direction(nums):
    left = 0 
    for right in range(len(nums)):
        if nums[right] != nums[left]:
            left+=1
            nums[left]=nums[right]
    
    return left +1
nums=["Anu", "Anu", "shreyash", "omkar", "Chirag"]
count=same_direction(nums)
print(nums[:count])
