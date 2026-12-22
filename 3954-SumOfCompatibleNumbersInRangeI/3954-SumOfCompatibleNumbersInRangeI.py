# Last updated: 12/22/2026, 12:57:27 PM
class Solution:
    def sumOfGoodIntegers(self, n: int, k: int) -> int:
        currSum = 0

        for x in range(n-k, n+k+1):
            if x <= 0:
                continue
            elif n & x == 0:
                currSum += x

        return currSum

