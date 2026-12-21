class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distList = []
        for x,y in points:
            distList.append((x * x + y * y, x, y))
        
        heapq.heapify(distList)
        res = []
        for i in range(k):
            tup = heapq.heappop(distList)
            res.append([tup[1], tup[2]])

        return res
        