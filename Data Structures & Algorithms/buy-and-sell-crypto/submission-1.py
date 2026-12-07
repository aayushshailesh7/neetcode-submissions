class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprice = 0
        minval = prices[0]
        for x in prices: 
            maxprice = max(maxprice, x - minval)
            minval = min(minval, x)
        return maxprice  
