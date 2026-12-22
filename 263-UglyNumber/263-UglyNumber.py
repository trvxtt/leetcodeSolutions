# Last updated: 12/22/2026, 12:59:37 PM
class Solution:
    def isUgly(self, n: int) -> bool:

        iterations = 32
        
        while iterations > 0:
            if n % 2 == 0:
                n = n/2
            elif n % 3 == 0:
                n = n/3
            elif n % 5 == 0:
                n = n/5

            if n == 1:
                iterations = 0
    
            iterations -= 1

        if n == 1:
            return True
        else:
            return False