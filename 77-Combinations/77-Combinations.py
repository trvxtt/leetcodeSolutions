# Last updated: 12/22/2026, 1:01:09 PM
class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res = []
        comb = []
        nums = [i+1 for i in range(n)]

        def backtrack(comb, start):
            if len(comb) == k:
                res.append(comb)
                return
            
            for i in range(n):
                if i>start:
                    backtrack(comb+[nums[i]], i)

        backtrack(comb, -1)
        return res


        