# Last updated: 12/22/2026, 12:58:46 PM
class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        
        def play(nums, sum1, sum2, p1):
            if not nums:
                return sum1, sum2

            if p1:
                return max(play(nums[1:], sum1+nums[0], sum2, 0), play(nums[:-1], sum1+nums[-1], sum2, 0))
            else:
                return min(play(nums[1:], sum1, sum2+nums[0], 1), play(nums[:-1], sum1, sum2+nums[-1], 1))

        # print(play(nums, 0, 0, 1))

        sum1, sum2 = play(nums, 0, 0, 1)

        if sum1 >= sum2:
            return True
        else:
            return False

            


        
            

                

            
                



            