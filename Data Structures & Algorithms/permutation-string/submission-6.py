class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        need = Counter(s1)
        window = Counter()
        n = len(s1)
        for right in range(len(s2)):
            window[s2[right]] += 1
            if right >= n:
                window[s2[right - n]] -= 1
                if window[s2[right - n]] == 0:
                    del window[s2[right - n]]
            if window == need:
                return True
        return False