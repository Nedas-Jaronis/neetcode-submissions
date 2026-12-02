class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        mapOne = defaultdict(int)
        mapTwo = defaultdict(int)

        for c in s:
            mapOne[c] += 1
        for c in t:
            mapTwo[c] += 1
        
        if mapOne == mapTwo:
            return True
        else:
            return False