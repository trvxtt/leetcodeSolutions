# Last updated: 12/22/2026, 12:58:50 PM
class Solution:
    def largestDivisibleSubset(self, nums: list[int]) -> list[int]:
        
        nums.sort()
        size = [1] * len(nums)
        prev = list(range(len(nums)))
        ans = []

        for i in range(1,len(nums)):
            for j in range(i-1, -1, -1):
                if nums[i] % nums[j] == 0:
                    if size[j]+1 > size[i]:
                        size[i] = size[j]+1
                        prev[i] = j

        print(size)
        print(prev)

        i = size.index(max(size))

        while prev[i] != i:
            ans.append(nums[i])
            i = prev[i]
        ans.append(nums[i])

        return ans[::-1]