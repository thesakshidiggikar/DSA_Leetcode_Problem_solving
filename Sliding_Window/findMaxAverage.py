def findMaxAverage(nums, k):
    curr_total = sum(nums[:k])
    max_total =  curr_total

    
    for i in range(k, len(nums)):
        left = nums[i-k]
        right = nums[i]

        curr_total = curr_total-left + right

        max_total = max(curr_total, max_total)

    


    return max_total/k
nums = [5]
print(findMaxAverage(nums, k=1))