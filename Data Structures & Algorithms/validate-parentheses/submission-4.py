class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1:
            return False
        open_brackets = {"(": ")", "{": "}", "[": "]"}
        closed_brackets = [open_brackets[key] for key in open_brackets]
        stack = []

        for c in s:
            if c in open_brackets:
                stack.append(open_brackets[c])
            elif stack and c in closed_brackets :
                val = stack.pop()
                if val != c:
                    return False
            else:
                return False
            
        if stack:
            return False
        return True
