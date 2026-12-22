# Last updated: 12/22/2026, 1:00:26 PM
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        temp = [0] * n

        for i in range(n):
            shiftIdx = (i+k) % n
            temp[shiftIdx] = nums[i]

        for i in range(n):
            nums[i] = temp[i]
        