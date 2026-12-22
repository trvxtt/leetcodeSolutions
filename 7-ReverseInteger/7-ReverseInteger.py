# Last updated: 12/22/2026, 1:02:50 PM
class Solution:
    def reverse(self, x: int) -> int:
        num = abs(x)
        numString = str(num)
        revString = numString[::-1]
        revNum = int(revString)
        if x<0 and 0-revNum>=-2147483648:
            return 0-revNum
        elif x>0 and revNum<=2147483647:
            return revNum
        else:
            return 0
        