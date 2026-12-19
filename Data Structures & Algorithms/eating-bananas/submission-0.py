class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        minCount = float('inf')
        while left <= right:
            mid = (right + left) // 2
            hours = 0
            for p in piles:
                hours += (p + mid - 1) // mid
            if hours <= h:
                minCount = min(minCount, mid)
                right = mid - 1
            else:
                left = mid + 1
        return minCount

