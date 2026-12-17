class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        count = {}
        max_edges = 0
        for row in wall:
            pos = 0
            for brick in row[:-1]:
                pos += brick
                count[pos] = count.get(pos, 0) + 1
                max_edges = max(max_edges, count[pos])
        return len(wall) - max_edges
        
