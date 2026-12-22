# Last updated: 12/22/2026, 12:59:51 PM
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        power = []

        for i in range(32):
            power.append(2**i)
            # power.append(-(2**i))

        if n in power:
            return True
        else:
            return False