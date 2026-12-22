# Last updated: 12/22/2026, 1:02:35 PM
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []
        for i in range(n-2):
            if i>0 and nums[i] == nums[i-1]: continue
            left = i+1
            right = n-1
            target = 0-nums[i]
            while left < right:
                s = nums[left]+nums[right]
                if s > target:
                    right -= 1
                elif s < target:
                    left += 1
                else: 
                    res.append([nums[i], nums[left], nums[right]])
                    while right>left and nums[right-1]==nums[right]:
                        right -= 1
                    right -= 1


        return res

