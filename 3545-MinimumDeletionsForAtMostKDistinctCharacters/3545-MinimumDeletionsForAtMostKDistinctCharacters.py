# Last updated: 12/23/2026, 9:58:03 AM
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        
        freq = {}

        for char in s:
            if char in freq:
                freq[char] += 1
            else:
                freq[char] = 1

        freq = sorted(freq.items(), key = lambda x: x[1])
        print(freq)

        if len(freq) <= k:
            return 0
        else:
            n = len(freq) - k
            res = 0
            for i in range(n):
                res += freq[i][1]
            return res

        