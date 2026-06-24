def isPalindrome(s):
    s1=""

    for ch in s:
        if ch.isalnum():
            s1+=ch.lower()
        
    t1=s1[::-1]
    if (s1==t1):
        return True
    return False


s="A man, a plan, a canal: Panama"
print(isPalindrome(s))
