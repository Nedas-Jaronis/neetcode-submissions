class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map1 = {}
        for i, num in enumerate(nums):
            map1[num] = i
        
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in map1 and i != map1[complement]:
                return [i, map1[complement]]
        