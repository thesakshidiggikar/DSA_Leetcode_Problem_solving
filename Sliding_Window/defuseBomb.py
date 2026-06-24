def decrypt(code, k):
    l1= len(code)
    l1.append(code[0:k-2])
    curr_subarray =[]
    curr_sum =  sum(code[1:k])

    for i in range(k+1,len(code)):
        left =  code[i-k]
        right =  code[i]

        curr_sum = curr_sum -left+ right 
        



code = [5,7,1,4]
decrypt(code, k=3)