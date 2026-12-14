class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxPrice = 0
        minPrice = prices[0]
        for x in prices:
            maxPrice = max(maxPrice, x - minPrice)
            minPrice = min(x, minPrice)
        return maxPrice
        
            



        