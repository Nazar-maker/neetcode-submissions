class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [10000] * (amount + 1)
        dp[0] = 0
        
        for a in range(1, amount+1):
            for c in coins:
                if a-c>=0:
                    dp[a] = min(dp[a], 1 + dp[a-c])
        return dp[amount] if dp[amount]!=10000 else -1

        