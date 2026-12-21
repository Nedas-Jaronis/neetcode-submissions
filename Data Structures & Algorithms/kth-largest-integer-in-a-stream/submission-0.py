class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = nums

    def add(self, val: int) -> int:
        self.nums.append(val)
        self.nums.sort()
        count = 0
        for i in range(len(self.nums) - 1, -1, -1):
            count += 1
            if count == self.k:
                return self.nums[i]
