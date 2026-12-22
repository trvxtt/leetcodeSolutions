# Last updated: 12/22/2026, 1:01:42 PM
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        word_map = {}
        res = []

        for word in strs:
            letters = ''.join(sorted(word))
            print(letters, word)
            if letters not in word_map:
                word_map[letters] = []
            word_map[letters].append(word)

        for word in word_map:
            words = []
            for s in word_map[word]:
                words.append(s)
            res.append(words)

        return res
        