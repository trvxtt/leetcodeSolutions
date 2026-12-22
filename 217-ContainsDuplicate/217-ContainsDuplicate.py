# Last updated: 12/22/2026, 1:00:09 PM
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:

        appearance = {}
        n = len(nums)

        for i in range(n):

            if nums[i] in appearance:
                appearance[nums[i]] += 1
            else:
                appearance[nums[i]] = 1

        # print(appearance)

        for key in appearance:
            if appearance[key] != 1:
                return True
            
        return False

    