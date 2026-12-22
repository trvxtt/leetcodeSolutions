# Last updated: 12/22/2026, 1:01:13 PM
class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        currInd = n-1
        while currInd>=0:
            if digits[currInd] == 9:
                digits[currInd] = 0
                currInd -= 1
            else: 
                digits[currInd] += 1
                break

        if currInd == -1:
            digits.insert(0, 1)
            
        return digits
                
        