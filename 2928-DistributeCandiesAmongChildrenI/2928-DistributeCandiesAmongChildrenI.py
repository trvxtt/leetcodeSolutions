# Last updated: 12/22/2026, 12:57:41 PM
class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:

        res = 0
        
        for x in range(limit+1):
            for y in range(limit+1):
                if n-x-y <= limit and n-x-y >= 0:
                    res+=1

        return res
                
        
        
