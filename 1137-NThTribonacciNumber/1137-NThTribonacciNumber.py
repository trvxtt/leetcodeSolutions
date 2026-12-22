# Last updated: 12/22/2026, 12:58:16 PM
class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0:
            return 0
        elif n == 1:
            return 1
        elif n == 2:
            return 1
        else:
            T = list(range(n+1))
            T[0] = 0
            T[1] = 1
            T[2] = 1
            for i in range(3,n+1):
                T[i] = T[i-1] + T[i-2] + T[i-3]
            return T[n]
        