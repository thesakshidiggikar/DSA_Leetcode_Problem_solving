def sortedSquares(nums):
    result = []
    for i in range(len(nums)):
        sq = nums[i]**2
        result.append(sq) 
    result.sort()
    return result

nums=[-4,-1,0,3,10]
print(sortedSquares(nums))