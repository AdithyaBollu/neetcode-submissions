class Solution:
    def climbStairs(self, n: int) -> int:
        steps = [1,2]

        dp = [0] * (n+1)

        dp[0] = 1

        for i in range(n + 1):
            for step in steps:
                if step <= i:
                    dp[i] = dp[i] + dp[i-step]
        
        return dp[n]
