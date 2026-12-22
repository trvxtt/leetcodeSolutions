# Last updated: 12/22/2026, 12:59:55 PM
class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        
        n = len(nums)
        nums.sort()
        votes = [1] * n
        candidate = 0

        for i in range(1,n):
            if nums[i] == nums[candidate]:
                votes[i] = votes[candidate] + 1
                candidate = i
            else:
                candidate = i

        res = []
        for i in range(n):
            if votes[i] > n//3 and nums[i] not in res:
                res.append(nums[i])

        return res

       
