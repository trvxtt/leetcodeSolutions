# Last updated: 12/22/2026, 1:01:10 PM
class Solution:
    def climbStairs(self, n: int) -> int:
        steps = list(range(n+1))
        steps[0] = 1
        steps[1] = 2
        for i in range(2,n):
            steps[i] = steps[i-1] + steps[i-2]
        return steps[n-1]
