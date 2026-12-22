# Last updated: 12/22/2026, 12:57:47 PM
class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        l = len(s)+len(spaces)
        res = [None]*l
        sIndex = 0
        for i in range(len(spaces)):
            res[i+spaces[i]] = " "
        for i in range(l):
            if res[i] is None:
                res[i]=s[sIndex]
                sIndex=sIndex+1
            
        # print(res)
        resString = ''.join(res)

        return resString

        