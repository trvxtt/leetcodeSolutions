# Last updated: 12/22/2026, 12:57:44 PM
class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        count = 0
        for word in words:
            if word.find(pref) == 0: count+=1
            else: continue
        return count
        