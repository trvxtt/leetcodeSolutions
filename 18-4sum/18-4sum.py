# Last updated: 12/22/2026, 1:02:23 PM
class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []
        
        for i in range(n-3):
            if i > 0 and nums[i-1] == nums[i]: continue
            for j in range(i+1, n-2):
                if j > i+1 and nums[j-1] == nums[j]: continue
                left = j+1
                right = n-1
                while left < right:
                    fourSum = nums[i] + nums[j] + nums[left] + nums[right]
                    if fourSum > target:
                        right -= 1
                    elif fourSum < target:
                        left += 1
                    else:
                        res.append([nums[i], nums[j], nums[left], nums[right]])
                        while nums[right] == nums[right-1] and right>left:
                            right -= 1
                        right -= 1
        return res
        