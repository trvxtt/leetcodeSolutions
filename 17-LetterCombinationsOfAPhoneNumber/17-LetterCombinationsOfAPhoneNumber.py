# Last updated: 12/22/2026, 1:02:30 PM
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        digits_map = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        results = [""]
        for dg in digits:
            new_results = []            
            for res in results:
                for ch in digits_map[dg]:
                    new_results.append(res+ch)

            # print(new_results)
            results = new_results

        return results
                    
                

        
        

            


                 