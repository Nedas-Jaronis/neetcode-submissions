class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []

        def dfs(i):
            totalSum = sum(subset)
            if totalSum == target:
                res.append(subset.copy())
                return
            if totalSum > target:
                return
            if i == len(nums):
                return
            
            subset.append(nums[i])
            dfs(i)

            subset.pop()
            dfs(i + 1)
            

        dfs(0)
        return res