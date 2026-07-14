class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = [0] * (amount+1)
        memo[0] = 1
        for c in coins:
            for i in range(1, amount + 1):
                if c <= i:
                    memo[i] = memo[i] + memo[i-c]
        print(memo)
        return memo[amount]




        # amount = 4
        # coins = [1,2,3]

        # For call c <= a
        # dp[a] = dp[a] + dp[a-c] 

        # amount = 3
        # c= 1
        # dp = [1, 1, 2, 2]
        # c= 2
        # dp = [1, 1, 2, 2+1,]
        # c= 3
        # dp = [1, 1, 2, 4,]

        # amount 4
        # c = 1
        # dp = [1, 1, 2, 4, 4]


        # 1+1+1
        # 1+2
        # 2+1
        # 3