# Last updated: 12/22/2026, 1:02:34 PM
class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        n = len(nums)
        nums.sort()
        minDiff = 1000000000
        res = 0
        for i in range(n-1):
            left = i+1
            right = n-1
            while left < right:
                threeSum = nums[i] + nums[right] + nums[left]
                if threeSum > target:
                    right -= 1
                elif threeSum < target:
                    left += 1
                else: return threeSum

                d = abs(threeSum - target)
                if d<minDiff:
                    minDiff = d
                    res = threeSum

        return res




        