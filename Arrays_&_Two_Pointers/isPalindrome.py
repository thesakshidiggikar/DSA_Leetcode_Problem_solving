def isPalindrome(str):
    left = 0
    right = len(str)-1
    if not str[left].isalnum():
        left+=1
    if not str[left].isalnum():
        right -=1
    str=str.lower()
    while left<right:
        if not str[left].isalnum():
            if str[left]==str[right]:
                left+=1
                right-=1
            else : 
                (str[left]!=str[right])
                return False 
        
    return True 

name = "race a carf"
print(isPalindrome(name))