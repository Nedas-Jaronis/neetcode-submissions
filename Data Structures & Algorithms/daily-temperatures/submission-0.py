class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        answer = [0] * n
        stk = []

        for i, temperature in enumerate(temperatures):
            while stk and temperature > stk[-1][0]:
                temp, idx = stk.pop()
                answer[idx] = i - idx
            stk.append((temperature, i))
        
        return answer