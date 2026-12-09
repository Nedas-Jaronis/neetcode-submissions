class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = {0: 1}
        count = 0
        curr = 0
        for num in nums:
            curr += num
            count += seen.get(curr - k, 0)
            seen[curr] = seen.get(curr, 0 ) + 1
        
        return count