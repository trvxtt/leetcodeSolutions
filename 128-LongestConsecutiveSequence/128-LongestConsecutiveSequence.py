# Last updated: 12/22/2026, 1:00:35 PM
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        if len(nums) == 0 or len(nums) == 1:
            return len(nums)

        setNums = set(nums) #O(n)
        starts = []
        
        for num in setNums: #O(n)
            if num + 1 in setNums and num - 1 not in setNums: #O(1)
                starts.append(num)

        if not starts:
            return 1

        setStarts = set(starts)
        maxLength = 0

        for num in setStarts: #O(n)
            length = 1
            temp = num
            while temp + 1 in setNums: #O(1)
                length += 1  
                temp += 1      

            maxLength = max(length, maxLength)

        return maxLength
        

        

        
        

