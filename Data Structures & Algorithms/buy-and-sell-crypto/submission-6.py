class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curr = float('inf')
        profit = float('-inf')
        for num in prices:
            curr = min(curr, num)
            profit = max(profit, num - curr)
        
        return profit