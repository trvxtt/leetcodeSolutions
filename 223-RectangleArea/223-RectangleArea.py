# Last updated: 12/22/2026, 1:00:03 PM
class Solution:
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
        cx1 = max(ax1, bx1)
        cx2 = min(ax2, bx2)

        cy1 = max(ay1, by1)
        cy2 = min(ay2, by2)

        aArea = (ax2-ax1)*(ay2-ay1)
        bArea = (bx2-bx1)*(by2-by1)
        
        if cx2 > cx1 and cy2 > cy1:
            cArea = (cx2-cx1)*(cy2-cy1)
        else:
            cArea = 0

        totalArea = aArea + bArea - cArea

        return totalArea