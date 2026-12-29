class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        res = []
        sub = []

        if not digits:
            return []

        def dfs(index):
            if index == len(digits):
                res.append("".join(sub))
                return
            letters = phone[digits[index]]

            for letter in letters:
                sub.append(letter)
                dfs(index + 1)
                sub.pop()
            
        
        dfs(0)
        
        return res