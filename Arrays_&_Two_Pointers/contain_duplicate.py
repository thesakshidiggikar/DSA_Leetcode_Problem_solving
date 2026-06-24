#contain dupicate

def contain_duplicate(nums):
    freq = {}

    for num in nums:
        freq[num]=freq.get(num, 0) +1

        if(freq[num]>1):
            return True 
    return False 
    
nums = [1,2,3,1]
print(contain_duplicate(nums))