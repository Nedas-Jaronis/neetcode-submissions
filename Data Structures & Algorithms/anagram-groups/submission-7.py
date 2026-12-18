class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map1 = defaultdict(list)
        for word in strs:
            sortedWord = "".join(sorted(word))
            map1[sortedWord].append(word)


        return list(map1.values())