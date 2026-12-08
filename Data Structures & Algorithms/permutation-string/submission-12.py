class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s2) < len(s1): 
            return False

        s1_freq = [0] * 26

        # Reference array
        for char in s1: 
            index = ord(char) - ord('a')
            s1_freq[index] = s1_freq[index] + 1


        window = [0] * 26
        # create first window 
        for i in range(len(s1)):
            index = ord(s2[i]) - ord('a')
            window[index] = window[index] + 1

        for i in range(len(s1), len(s2)): 
            if window == s1_freq: 
                return True

            index = ord(s2[i]) - ord('a')
            window[index] = window[index] + 1

            remove = ord(s2[i - len(s1)]) - ord('a')
            window[remove] = window[remove] - 1
        
        return window == s1_freq