def runningSum(nums):
    sum = 0
    result=[]
    for i in range (len(nums)):
        sum+=nums[i]
        result.append(sum)
    return result

nums = [1,2,3,4]
runningSum(nums)
print(runningSum(nums))