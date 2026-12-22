# Last updated: 12/22/2026, 12:59:10 PM
class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:

        n = len(nums)

        if n == 1 or n == 2:
            return False
        
        smallestSoFar = nums[0]
        secondSmallest = inf

        for i in range(len(nums)):
            if nums[i] < smallestSoFar:
                smallestSoFar = nums[i]
            elif nums[i] > smallestSoFar and nums[i] < secondSmallest:
                secondSmallest = nums[i]
            elif nums[i] > secondSmallest:
                return True        

        return False