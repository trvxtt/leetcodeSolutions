# Last updated: 12/22/2026, 1:02:01 PM
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        path = []

        def backtrack(path, sum_path, start):
            # print(path, sum_path)
            if sum_path == target:   
                res.append(path)
                return

            for i in range(len(candidates)):
                num = candidates[i]
                if sum_path + num <= target and i >= start:
                    backtrack(path + [num], sum_path + num, i)

        backtrack(path, 0, 0)
        return res
                