# Last updated: 12/22/2026, 12:58:15 PM
class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        words = sentence.split()
        for word in words:
            if word.find(searchWord) == 0: 
                return words.index(word)+1
            else: continue

        return -1

        