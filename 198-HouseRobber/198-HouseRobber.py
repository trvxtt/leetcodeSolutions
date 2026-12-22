# Last updated: 12/22/2026, 1:00:23 PM
class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        elif n == 2:
            return max(nums[0], nums[1])
        else:
            f = list(range(n+1))
            f[0] = nums[0]
            f[1] = max(nums[0], nums[1])
            f[2] = max(nums[1], nums[0] + nums[2])
            for i in range(3,n):
                f[i] = max(f[i-2]+nums[i], f[i-3]+nums[i])
            return max(f[n-1], f[n-2])
        