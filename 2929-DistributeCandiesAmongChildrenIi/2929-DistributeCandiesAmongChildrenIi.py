# Last updated: 12/22/2026, 12:57:39 PM
class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:

        res = 0
        
        for i in range(0, min(limit,n)+1):
            res += max(min(limit, n - i) - max(0, n - i - limit) + 1, 0)

        return res