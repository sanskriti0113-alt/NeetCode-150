def maxProfit(prices: list[int]) -> int:
    # profit=0
    # for i in range(len(prices)):
    #     for j in range(i,len(prices)):
    #         if i<j:
    #             diff=prices[j]-prices[i]
    #             profit=max(profit,diff)
    #time complexity-O(n^2)
    profit = 0
    l = 0
    r = 1
    while r < len(prices):
        if prices[l] < prices[r]:
            diff = prices[r] - prices[l]
            profit = max(profit, diff)
        else:
            l = r
        r += 1
    return profit
#time complexity-O(n)

print(maxProfit([10,1,5,6,7,1]))
            
            


        