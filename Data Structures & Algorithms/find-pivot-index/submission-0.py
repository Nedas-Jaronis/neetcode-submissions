class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        n = len(nums)

        prefix = [0] * n
        total = 0
        for i in range(n):
            total += nums[i]
            prefix[i] = total

        suffix = [0] * n
        total = 0
        for i in range(n - 1, -1, -1):
            total += nums[i]
            suffix[i] = total
        
        for i in range(n):
            if prefix[i] == suffix[i]:
                return i
        
        return -1