# Last updated: 12/22/2026, 12:58:48 PM
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        i = 0
        j = 0
        found = []
        
        while i < len(s) and j < len(t):
            print(i,j)
            if s[i] != t[j]:
                j+=1
            else:
                found.append(j)
                i+=1
                j+=1

        if len(found) == len(s):
            return True
        else:
            return False
