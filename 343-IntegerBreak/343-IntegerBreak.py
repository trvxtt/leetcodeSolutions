# Last updated: 12/22/2026, 12:59:05 PM
class Solution:
    def integerBreak(self, n: int) -> int:

        num = n
        k_1 = 0

        if n == 2:
            return 1

        if n == 3:
            return 2

        while num >= 3:
            num -= 3
            k_1+=1

        k_2 = 0
        if num == 1:
            k_1 -= 1
            k_2 = 2

        if num == 2:
            k_2 = 1

        return (3**k_1 * 2**k_2)