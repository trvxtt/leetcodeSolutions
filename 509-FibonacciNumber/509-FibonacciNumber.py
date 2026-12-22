# Last updated: 12/22/2026, 12:58:28 PM
class Solution:
    def fib(self, n: int) -> int:
        if n>0:
            F = list(range(n+1))
            F[0] = 0
            F[1] = 1
            for i in range(2,n+1):
                F[i] = F[i-1] + F[i-2]
            return F[n]
        else:
            return 0