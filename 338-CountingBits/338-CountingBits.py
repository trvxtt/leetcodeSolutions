# Last updated: 12/22/2026, 12:59:07 PM
class Solution:
    def countBits(self, n: int) -> list[int]:
        
        ans = [0]
        power = 0
        
        for i in range(1,n+1):
            print(power)
            if i == 2**power:
                ans.append(1)
                power += 1
            else:
                ans.append(ans[2**(power-1)]+ans[i-2**(power-1)])

        return ans

            
