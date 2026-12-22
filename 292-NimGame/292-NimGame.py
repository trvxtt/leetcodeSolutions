# Last updated: 12/22/2026, 12:59:23 PM
class Solution:
    def canWinNim(self, n: int) -> bool:
        if n % 4 == 0:
            return False
        else:
            return True