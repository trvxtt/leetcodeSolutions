# Last updated: 12/22/2026, 1:01:01 PM
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        
        subsets = [[]]
        
        for subset in subsets:
            for num in nums:
                if num not in subset and sorted(subset+[num]) not in subsets:
                    subsets.append(sorted(subset+[num]))
                
        return subsets

        