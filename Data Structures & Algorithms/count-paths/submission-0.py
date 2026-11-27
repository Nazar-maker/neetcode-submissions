class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = {}
        def dfs(i, j):
            if (i, j) in dp:
                return dp[(i, j)]
            if i == n-1 and j == m-1:
                return 1
            if i >= n or j >= m:
                return 0

            right = dfs(i+1, j)
            down = dfs(i, j+1)
            dp[(i, j)] = right + down


            return right + down

        return dfs(0, 0)

        