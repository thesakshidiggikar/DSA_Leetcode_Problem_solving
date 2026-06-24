#Two pointer 
def Two_Pointer(nums, target):
    for left in range(len(nums)):
        print(nums[left])
        for right in range(left+1, len(nums)):
            print(f"###{nums[right]}")
            # if(nums[left]+nums[right] ==target):
            #     return [left, right] 
    print(nums[8])
    return []


nums = [2,4,7,8,11,19,31]
target= 20
print(Two_Pointer(nums, target))
