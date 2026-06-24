def isAnagram(s,t):
    freq={}
    if len(s)!=len(t):
        return False 
    
    for ch in s:
        if ch in freq:
            freq[ch]=freq.get(ch, 0)+1

    for ch in t:
        if ch in freq:
            freq[ch]-=1
        
    for val in freq.values():
        if val !=0:
            return False 
    return True 

s="anagram"
t="nagaram"

print(isAnagram(s, t))