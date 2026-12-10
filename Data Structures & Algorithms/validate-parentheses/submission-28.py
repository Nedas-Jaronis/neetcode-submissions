class Solution:
    def isValid(self, s: str) -> bool:
        stk = []
        pairs = {'(':')', '[':']', '{':'}'}
        for c in s:
            if c in pairs:
                stk.append(c)
            else:
                if stk and pairs[stk[-1]] == c:
                    stk.pop()
                else:
                    return False
        
        return not stk