class Solution:
    def maxProfit(self, p: List[int]) -> int:
        dp = [0]*len(p)
        for i in range(0, len(p)):
            for j in range(0, i) :
                dp[i] = max(dp[j], p[i] - p[j] + dp[j])
        return dp[len(p) - 1]