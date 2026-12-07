class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        n = len(heights)
        ans = [0] * n
        stk = []
        for i in range(n):
            while stk and heights[i] > stk[-1][0]:
                val, idx = stk.pop()
                ans[idx] += 1

            if stk:
                ans[stk[-1][1]] += 1
            stk.append([heights[i], i])
        
        return ans