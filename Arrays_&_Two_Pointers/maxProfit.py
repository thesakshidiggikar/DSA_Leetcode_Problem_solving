def maxProfit(prices):
    curr_max_profit = 0
    for buy in range(len(prices)):
        for sell in range(len(prices)):
            new_profit=prices[sell]-prices[buy]
            curr_max_profit = max(curr_max_profit , new_profit)
            

    return curr_max_profit

prices = [7,1,5,3,6,4]
print(maxProfit(prices)) #TLE Error , its a brute Force approach