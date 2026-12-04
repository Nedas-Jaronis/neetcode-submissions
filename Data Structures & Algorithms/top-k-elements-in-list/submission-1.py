class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countDict = Counter(nums)

        items = sorted(countDict.items(), key=lambda x: x[1], reverse=True)
        ans = []
        count = 0
        for num, freq in items:
            if count < k:
                ans.append(num)
            else:
                break
            count += 1

        return ans