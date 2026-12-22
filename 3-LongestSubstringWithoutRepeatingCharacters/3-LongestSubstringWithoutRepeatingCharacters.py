# Last updated: 12/22/2026, 1:03:04 PM
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        last_seen = {}
        l = 0
        r = 0
        length = 0

        if n == 1:
            return 1

        while r < n-1:
            substr = s[l:r+1]
            last_seen[s[r]] = r

            if s[r+1] not in substr:
                r += 1
            else:
                l = last_seen[s[r+1]] + 1

            if r - l + 1 > length:
                length = r - l + 1

        return length

        