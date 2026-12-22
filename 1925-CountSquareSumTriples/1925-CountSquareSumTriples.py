# Last updated: 12/22/2026, 12:58:03 PM
class Solution:
    def countTriples(self, n: int) -> int:
        
        res = 0

        for a in range(1,n+1):
            for b in range(1,n+1):
                if sqrt(a**2 + b**2) <= n and int(sqrt(a**2 + b**2))**2 == a**2 + b**2:
                    res+=1

        return res
        