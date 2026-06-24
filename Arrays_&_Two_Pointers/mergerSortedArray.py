def merge_arrays(nums1, m, nums2, n):


result = []

# Pointer for nums1
i = 0

# Pointer for nums2
j = 0

# Jab tak dono arrays me elements bache hain
while i < m and j < n:

    # nums1 wala chhota ya equal hai
    if nums1[i] <= nums2[j]:
        result.append(nums1[i])
        i += 1

    # nums2 wala chhota hai
    else:
        result.append(nums2[j])
        j += 1

# nums1 me kuch elements bache hain
while i < m:
    result.append(nums1[i])
    i += 1

# nums2 me kuch elements bache hain
while j < n:
    result.append(nums2[j])
    j += 1

return result
```

nums1 = [1,2,3,0,0,0]
m = 3

nums2 = [2,5,6]
n = 3

print(merge_arrays(nums1, m, nums2, n))
