# Last updated: 12/22/2026, 1:00:12 PM
class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        
        res = []

        def backtrack(path, remaining):
            if sum(path) == n and sorted(path) not in res and len(path) == k:
                res.append(sorted(path))
                return

            for i in range(len(remaining)):
                backtrack(path+[remaining[i]], remaining[:i]+remaining[i+1:])

        backtrack([], [1,2,3,4,5,6,7,8,9])
        return res