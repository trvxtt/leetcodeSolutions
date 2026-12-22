# Last updated: 12/22/2026, 12:57:29 PM
class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        
        nums.sort()
        res = []

        temp = [i for i in range(nums[0], nums[-1]+1)]

        for i in range(len(temp)):
            if temp[i] not in nums:
                res.append(temp[i])

        return res