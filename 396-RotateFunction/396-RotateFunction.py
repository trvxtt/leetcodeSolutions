# Last updated: 12/23/2026, 9:58:38 AM
class Solution:
    def maxRotateFunction(self, nums: list[int]) -> int:
        
        n = len(nums)

        if n == 1:
            return 0

        f = [0] * n
        
        for i in range(n):
            f[0] += i*nums[i]

        sumfw = [0] * n
        sumbw = [0] * n

        for i in range(1,n):
            sumfw[i] = sumfw[i-1] + nums[i-1]

        for i in range(n-2, -1, -1):
            sumbw[i] = sumbw[i+1] + nums[i+1]

       
        sumexc = [0] * n

        for i in range(n):
            sumexc[i] = sumfw[i] + sumbw[i]

        for i in range(1,n):
            f[i] = f[i-1] + sumexc[n-i] - (n-1) * nums[n-i]

        return max(f)