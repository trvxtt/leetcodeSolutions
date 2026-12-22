# Last updated: 12/22/2026, 1:01:47 PM
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []
        path = []

        def backtrack(path, remaining):
            if not remaining:
                res.append(path)
                return
            
            for i in range(len(remaining)):
                backtrack(path + [remaining[i]], remaining[:i]+remaining[i+1:])

        backtrack(path, nums)
        return res