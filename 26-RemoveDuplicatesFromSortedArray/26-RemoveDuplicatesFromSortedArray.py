# Last updated: 12/22/2026, 1:02:18 PM
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        seen = []
        res = 0

        for i in range(len(nums)):
            if nums[i] not in seen:
                seen.append(nums[i])
                res += 1
            
        for i in range(len(seen)):
            nums[i] = seen[i]
        
        return res

