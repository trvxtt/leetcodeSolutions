# Last updated: 12/22/2026, 1:02:16 PM
class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        n = len(nums)
        res = n
        temp = nums.copy()

        for i in range(n):
            if nums[i] == val:
                res -= 1
                temp.remove(nums[i])

        for i in range(len(temp)):
            nums[i] = temp[i]

        return res