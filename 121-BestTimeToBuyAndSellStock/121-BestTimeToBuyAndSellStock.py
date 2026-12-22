# Last updated: 12/22/2026, 1:00:47 PM
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max = 0
        length = len(prices)
        minPrice = prices[0]
        for i in range(length):
            if prices[i] < minPrice:
                minPrice = prices[i]
            else:
                if prices[i]-minPrice > max:
                    max = prices[i]-minPrice
        return max
                
        