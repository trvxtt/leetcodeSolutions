# Last updated: 12/22/2026, 12:57:22 PM
class Solution:
    def maxProduct(self, n: int) -> int:
        
        # s = str(n)
        # maxProd = 0

        # for i in range(len(s)):
        #     for j in range(i+1, len(s)):
        #         prod = int(s[i]) * int(s[j])
        #         maxProd = max(prod, maxProd)

        # return maxProd

        listN = list(str(n))

        biggest = max(listN)
        listN.remove(biggest)

        secondBiggest = max(listN)

        return int(biggest) * int(secondBiggest)

        