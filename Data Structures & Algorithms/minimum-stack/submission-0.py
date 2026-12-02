class MinStack:

    def __init__(self):
        self.stk = []

    def push(self, val: int) -> None:
        cur_min = val if not self.stk else min(val, self.stk[-1][1])
        self.stk.append((val, cur_min))

    def pop(self) -> None:
        self.stk.pop()

    def top(self) -> int:
        return self.stk[-1][0]

    def getMin(self) -> int:
        return self.stk[-1][-1]
