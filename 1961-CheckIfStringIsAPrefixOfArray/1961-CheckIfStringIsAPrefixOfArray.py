# Last updated: 12/22/2026, 12:57:58 PM
class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        while len(words) != 0:
            string = ''.join(words)
            if string==s: 
                # print(string)
                return True
            else:
                del words[-1]

        return False
        

        