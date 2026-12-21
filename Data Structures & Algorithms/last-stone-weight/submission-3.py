class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-s for s in stones]
        heapq.heapify(maxHeap)
        while len(maxHeap) > 1:
            first = -heapq.heappop(maxHeap)
            second = -heapq.heappop(maxHeap)
            if first != second:
                diff = abs(first - second)
                heapq.heappush(maxHeap, -diff)
        return -maxHeap[0] if len(maxHeap) > 0 else 0
