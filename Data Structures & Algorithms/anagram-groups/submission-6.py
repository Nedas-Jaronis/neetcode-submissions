class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        wordDict = defaultdict(list)
        for word in strs:
            sortedWord = sorted(word)
            sortedWord = "".join(sortedWord)
            wordDict[sortedWord].append(word)
        
        for key, value in wordDict.items():
            ans.append(value)
        
        return ans
