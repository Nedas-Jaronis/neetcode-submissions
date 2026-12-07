class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stk = []
        for token in tokens:
            if stk and token in "+-/*":
                right = int(stk.pop())
                left = int(stk.pop())
                if token == '+':
                    stk.append(int(left + right))
                elif token == '-':
                    stk.append(int(left - right))
                elif token == '/':
                    stk.append (int(left / right))
                else:
                    stk.append(int(left * right))
            else:
                stk.append(int(token))
        
        return stk.pop()