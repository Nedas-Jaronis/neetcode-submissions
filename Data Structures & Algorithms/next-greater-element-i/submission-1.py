class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        stk = []
        nxt = {}
        for num in nums2:
            while stk and num > stk[-1]:
                smaller = stk.pop()
                nxt[smaller] = num
            stk.append(num)
        res = []
        for x in nums1:
            if x in nxt:
                res.append(nxt[x])
            else:
                res.append(-1)
        return res