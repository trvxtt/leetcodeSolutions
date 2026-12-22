# Last updated: 12/22/2026, 1:02:19 PM
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []

        def backtrack(path, num_close, num_open):
            if num_open == n and num_close == n:
                res.append(path)
                return
 
            for ch in '()':
                if ch == '(' and num_open < n:
                    backtrack(path+ch, num_close, num_open+1)
                
                elif ch == ')' and num_close < num_open:
                    backtrack(path+ch, num_close+1, num_open)
              
        path = '('
        backtrack(path, 0, 1)
        return res