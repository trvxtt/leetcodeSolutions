# Last updated: 12/22/2026, 1:00:43 PM
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        length = len(prices)
        minPrice = prices[0]
        maxProfit = 0
        totalProfit = 0
        for i in range(length):
            if minPrice > prices[i]:
                minPrice = prices[i]
            else:
                if prices[i] - minPrice > maxProfit:
                    maxProfit = prices[i] - minPrice
                    totalProfit += maxProfit
                    maxProfit = 0
                    minPrice = prices[i]

            print(minPrice)

        return totalProfit
