class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        time = 0
        count = Counter(tasks)
        maxHeap = [-c for c in count.values()]
        heapq.heapify(maxHeap)
        q = deque()


        while q or maxHeap:
            time += 1
            if maxHeap:
                popped = heapq.heappop(maxHeap)
                popped += 1
                if popped != 0:
                    q.append((popped, time + n))
            if q:
                if q[0][1] == time:
                    val, timeNew = q.popleft()
                    heapq.heappush(maxHeap, val)

        return time