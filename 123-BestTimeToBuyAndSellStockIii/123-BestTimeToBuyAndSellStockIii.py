# Last updated: 12/22/2026, 1:00:40 PM
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        length = len(prices)
        f1 = -prices[0]
        f3 = -prices[0]
        f2 = 0
        f4 = 0
        for i in range(length):
            f1 = max(-prices[i],f1)
            f2 = max(f1+prices[i],f2)
            f3 = max(f2-prices[i],f3)
            f4 = max(f3+prices[i],f4)
            print(f1,f2,f3,f4)
        return f4

            
                
        
                    

        