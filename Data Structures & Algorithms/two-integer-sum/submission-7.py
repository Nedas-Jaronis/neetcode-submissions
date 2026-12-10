class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in seen:
                if seen[complement] < i:
                    return [seen[complement], i]
                else:
                    return [i, seen[complement]]
            else:
                seen[nums[i]] = i