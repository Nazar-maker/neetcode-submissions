class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = {}
        def dfs(i):
            if i == len(s): return True
            if i in dp: return dp[i] 
            for word in wordDict:
                if s.startswith(word, i) and dfs(i+len(word)):
                    dp[i] = True
                    return True
            dp[i] = False
            return False
        
        return dfs(0)