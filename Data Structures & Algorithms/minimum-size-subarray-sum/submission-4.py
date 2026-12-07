class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        total = 0
        minCount = float('inf')
        for right in range(len(nums)):
            total += nums[right]
            while total >= target:
                minCount = min((right - left + 1), minCount)
                total -= nums[left]
                left += 1
        
        if minCount == float('inf'):
            return 0
        else:
            return minCount
