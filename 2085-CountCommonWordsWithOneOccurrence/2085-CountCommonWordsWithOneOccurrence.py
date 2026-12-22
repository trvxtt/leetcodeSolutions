# Last updated: 12/22/2026, 12:57:57 PM
class Solution:
    def countWords(self, words1: List[str], words2: List[str]) -> int:
        count = 0
        for word in words1:
            if word in words2:
                if words1.count(word) == 1 and words2.count(word) == 1:
                    count += 1
                else: continue
            else: continue
        return count
        