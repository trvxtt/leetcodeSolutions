# Last updated: 12/22/2026, 1:01:59 PM
class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        path = []

        candidates.sort()

        def backtrack(path, sum_path, start):
            # print(path, sum_path)
            if sum_path == target:   
                res.append(path)
                return

            for i in range(start,len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue

                num = candidates[i]

                if sum_path + num > target:
                    break

                backtrack(path + [num], sum_path + num, i + 1)
                

        backtrack(path, 0, 0)
        return res