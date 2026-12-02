class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        for i in range(len(nums)):
            seen.add(nums[i])

        run = 0
        maxRun = 0  
        for x in seen:
            if x - 1 not in seen:
                length = 1
                while x + length in seen:
                    length += 1
                maxRun = max(maxRun, length)
        return maxRun