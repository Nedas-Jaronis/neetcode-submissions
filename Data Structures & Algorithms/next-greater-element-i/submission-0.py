class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        stk = []
        nxt = {}
        for num in nums2:
            while stk and num > stk[-1]:
                smaller = stk.pop()
                nxt[smaller] = num
            stk.append(num)
        return [nxt.get(x, -1) for x in nums1]
        
        