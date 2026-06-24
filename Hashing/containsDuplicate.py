def containsDuplicate(nums):
    seen = set()

    for num in nums:
        if num in seen:
            return True 
        else :# nahi toh add kardo 
            seen.add(num)

nums =[1,2,3,1]
print(containsDuplicate(nums))