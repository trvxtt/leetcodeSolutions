# Last updated: 12/22/2026, 12:58:36 PM
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        f = list(range(n+2))
        f[0] = cost[0]
        f[1] = cost[1]
        for i in range(2,n):
            f[i] = min(f[i-1]+cost[i], f[i-2]+cost[i])
        return min(f[n-1], f[n-2])
        

            
        