# Last updated: 12/22/2026, 1:02:47 PM
class Solution:
    def maxArea(self, height: List[int]) -> int:
        n = len(height)
        maxArea = 0
        pointer1 = 0
        pointer2 = n-1
        while pointer1 != pointer2:
            area = min(height[pointer1], height[pointer2]) * (pointer2 - pointer1)
            print(height[pointer1], height[pointer2], area)
            if area > maxArea:
                maxArea = area
            
            if height[pointer1] > height[pointer2]:
                pointer2 -= 1
            else: 
                pointer1 += 1
        
        return maxArea                
        