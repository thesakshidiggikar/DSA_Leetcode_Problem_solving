def maximum_subarray(nums):

    current_sum = nums[0]
    max_sum = nums[0]

    for num in nums[1::]:
        current_sum = max(current_sum+num, num)
    
        if current_sum>max_sum:
            max_sum=current_sum
    return max_sum

nums = [-2,1,-3,4,-1,2,1,-5,4]

print(maximum_subarray(nums))