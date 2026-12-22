# Last updated: 12/22/2026, 1:02:24 PM
class Solution:
    def isValid(self, s: str) -> bool:
        lifo = []
        i = 0
        while i < len(s):
            if s[i] in "({[":
                lifo.append(s[i])
                i += 1
            elif s[i] in ")}]" and lifo:
                if s[i] == "}" and lifo[-1] == "{":
                    lifo.pop()
                    i += 1
                elif s[i] == ")" and lifo[-1] == "(":
                    lifo.pop()
                    i += 1
                elif s[i] == "]" and lifo[-1] == "[":
                    lifo.pop()
                    i += 1
                else:
                    break
            else:
                return False

        if not lifo:
            return True
        else:
            return False
                
