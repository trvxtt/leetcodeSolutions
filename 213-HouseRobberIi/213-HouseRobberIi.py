# Last updated: 12/22/2026, 1:00:18 PM
class Solution:
    def rob(self, nums: list[int]) -> int:
        
        n = len(nums)

        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])
        if n == 3:
            return max(nums[1], nums[0], nums[2])

        dp_1 = [0] * (n-1)
        dp_1[0] = nums[0]
        dp_1[1] = nums[1]
        dp_1[2] = max(dp_1[1], dp_1[0] + nums[2])

        for i in range(3,n-1):
            dp_1[i] = max(dp_1[i-2]+nums[i], dp_1[i-3]+nums[i])

        maxNoLast = max(dp_1[n-2], dp_1[n-3])

        dp_2 = [0] * (n-1)
        dp_2[0] = nums[1]
        dp_2[1] = nums[2]
        dp_2[2] = max(dp_2[1], dp_2[0]+nums[3])

        for i in range(3,n-1):
            dp_2[i] = max(dp_2[i-2]+nums[i+1], dp_2[i-3]+nums[i+1])

        maxNoFirst = max(dp_2[n-2], dp_2[n-3])

        return max(maxNoFirst, maxNoLast)
