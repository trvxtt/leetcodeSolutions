# Last updated: 12/22/2026, 1:00:05 PM
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        
        appearance = {}

        for i in range(len(nums)):
            if nums[i] not in appearance:
                appearance[nums[i]] = i
            else:
                if abs(i - appearance[nums[i]]) <= k:
                    return True
                else:
                    appearance[nums[i]] = i

        return False