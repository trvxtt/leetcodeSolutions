# Last updated: 12/22/2026, 1:02:04 PM
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        n = len(nums)
        index = 0

        for i in range(n):
            if nums[i] == target:
                index = i
            elif nums[i] > target:
                break
            else:
                index += 1

        return index
