# Last updated: 12/22/2026, 12:57:26 PM
class Solution:
    def smallestNumber(self, n: int, t: int) -> int:

        def digitProd(n):
            prod = 1
            while n > 0:
                dg = n % 10
                prod *= dg
                n //= 10
            return int(prod)

        for i in range(n, 1000):
            if digitProd(i) % t == 0:
                break

        return i