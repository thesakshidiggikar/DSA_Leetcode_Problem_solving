def sliding_window(prices, window_size):
    curr_total = sum(prices[0:window_size])
    best_total = curr_total
    for i in range(window_size, len(prices)):
        left = prices[i-window_size]
        right = prices[i]
        curr_total = curr_total -left +right 

        # window =prices[i-window_size+ 1:i+1]


        if(curr_total>best_total):
            best_total=curr_total
    return best_total
prices = [2,4,6,1,7,3,5]
ans = sliding_window(prices,3)
print(ans)
