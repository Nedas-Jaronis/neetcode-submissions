class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        subset = []

        def dfs(openP, closedP):
            if openP == n and closedP == n:
                res.append("".join(subset))
                return
            if openP < n:
                subset.append('(')
                dfs(openP + 1, closedP)
                subset.pop()
            if closedP < openP:
                subset.append(')')
                dfs(openP, closedP + 1)
                subset.pop()
        dfs(0, 0)
        return res