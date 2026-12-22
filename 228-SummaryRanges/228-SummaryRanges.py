# Last updated: 12/22/2026, 1:00:00 PM
class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        n = len(nums)
        res = []
        start = 0
        end = 0

        if n == 0:
            return []

        if n == 1:
            return [f"{nums[0]}"]

        for i in range(1, n):
            if nums[i] == nums[i-1]+1 and start <= end:
                end = i
            else:
                if nums[start] != nums[end] and f"{nums[start]}->{nums[end]}" not in res:
                    res.append(f"{nums[start]}->{nums[end]}")
                elif nums[start] == nums[end] and f"{nums[start]}" not in res:
                    res.append(f"{nums[start]}")
                start = i
                end = i

        if nums[start] != nums[end] and f"{nums[start]}->{nums[end]}" not in res:
            res.append(f"{nums[start]}->{nums[end]}")
        elif nums[start] == nums[end] and f"{nums[start]}" not in res:
            res.append(f"{nums[start]}")

        return res
