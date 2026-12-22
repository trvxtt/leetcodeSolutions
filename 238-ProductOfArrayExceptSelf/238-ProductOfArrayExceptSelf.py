# Last updated: 12/22/2026, 12:59:48 PM
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        
        n = len(nums)
        forward = [1] * n
        backward = [1] * n

        for i in range(1, n):
            forward[i] = forward[i-1] * nums[i-1]

        for j in range(n-2, -1, -1):
            backward[j] = backward[j+1] * nums[j+1]
        

        res = [0] * n
        for i in range(n):
            res[i] = forward[i] * backward[i]

        return res