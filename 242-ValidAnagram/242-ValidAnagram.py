# Last updated: 12/22/2026, 12:59:40 PM
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        sChars = list(s)
        tChars = list(t)

        index = 0

        while index < min(len(s), len(t)):
            if s[index] in sChars:
                sChars.remove(s[index])
            if s[index] in tChars:
                tChars.remove(s[index])
            index+=1

        if not sChars and not tChars:
            return True
        else:
            return False