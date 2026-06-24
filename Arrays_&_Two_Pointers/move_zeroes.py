def move_zeroes(nums):
    slow = 0 
    for fast  in range(len(nums)):
        if(nums[fast]!=0):
            nums[slow]=nums[fast]
            slow+=1
            continue

    for i in range(slow, len(nums)):
        nums[i] = 0

nums = [0,1,0,3,12]
move_zeroes(nums)
print(nums)