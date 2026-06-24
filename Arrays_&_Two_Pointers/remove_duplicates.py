
def removeDuplicates(nums):
    slow = 0
    for fast in range(len(nums)):
        if (nums[fast]!=nums[slow]):
            slow+=1 
            nums[slow]=nums[fast]
            
            continue
    return slow+1

nums = [1,1,2]
print(removeDuplicates(nums))


        