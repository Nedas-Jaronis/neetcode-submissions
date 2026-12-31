class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        ready = []
        for value in counts.values():
            ready.append(-value)
        heapq.heapify(ready)
        cooldown = deque()
        time = 0

        while cooldown or ready:
            time += 1
            if ready:
                val = -heapq.heappop(ready)
                val -= 1
                if val > 0:
                    cooldown.append((val, time + n))
            if cooldown:
                val = cooldown[0]
                if val[1] <= time:
                    heapq.heappush(ready, -val[0])
                    cooldown.popleft()
        return time