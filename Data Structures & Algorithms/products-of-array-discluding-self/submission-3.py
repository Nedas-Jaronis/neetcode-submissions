class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left = [0] * n
        right = [0] * n
        curr = 1
        for i in range(n):
            left[i] = curr
            curr *= nums[i]
        
        curr = 1
        for i in range(n - 1, -1, -1):
            right[i] = curr
            curr *= nums[i]
        ans = [0] * n
        for j in range(n):
            ans[j] = left[j] * right[j]

        
        return ans