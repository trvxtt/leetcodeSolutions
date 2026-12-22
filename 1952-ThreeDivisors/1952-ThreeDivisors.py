# Last updated: 12/22/2026, 12:58:00 PM
class Solution:
    def isThree(self, n: int) -> bool:
        
        num = int(sqrt(n))

        divisor = 0
        for i in range(1,num):
            if n % i == 0:
                divisor += 1

        if divisor == 1 and num**2 == n:
            return True
        else:
            return False