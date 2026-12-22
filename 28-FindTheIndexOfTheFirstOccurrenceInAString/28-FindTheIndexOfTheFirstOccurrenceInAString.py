# Last updated: 12/22/2026, 1:02:08 PM
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:

        hlen = len(haystack)
        nlen = len(needle)
        found = []

        for i in range(hlen - nlen + 1):
            # print(i, haystack[i:i+nlen], needle)
            if haystack[i:i+nlen] == needle:
                found.append(i)

        if found:
            return min(found)
        else:
            return -1