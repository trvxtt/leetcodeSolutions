# Last updated: 12/22/2026, 12:59:18 PM
class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n <= 0:
            return False
        while n > 1:
            if n % 3 == 0:
                n /= 3
            else:
                return False
        return True

        # power = []

        # for i in range(32):
        #     power.append(3**i)

        # if n in power:
        #     return True
        # else:
        #     return False