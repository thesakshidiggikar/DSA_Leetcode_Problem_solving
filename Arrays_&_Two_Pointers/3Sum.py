def three_sum(nums):
    nums.sort()
    result =[]

    for i in range(len(nums)):
        #removing duplicates
        if i>0 and nums[i] ==nums[i-1]: # i must be greater then 0 and current i element should be queal to last element
            continue
        j = i+1 # j
        k = len(nums)-1 # k

        while j <k : #bcoz we sorted it in line 2
            total = nums[i]+nums[j]+nums[k]
            if total<0:
                j +=1
            elif total >0:
                k -=1
            else:
                result.append([nums[i],nums[j], nums[k]])

            j+=1
            k -=1

            #duplicate j value skip karo
            while j< k and nums[j]==nums[j-1]:
                j +=1

            #duplicate j value skip karo
            while j <k and nums[k] ==nums[k+2]:
                k+
