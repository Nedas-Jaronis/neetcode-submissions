class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stk = []

        for token in tokens:
            if token in "+-*/":
                right = stk.pop()
                left = stk.pop()
                if token == '+': stk.append(left + right)
                elif token == '-': stk.append(left - right)
                elif token == '*': stk.append(left * right)
                else: stk.append(int(left / right))
            else:
                stk.append(int(token))
        return stk[-1]