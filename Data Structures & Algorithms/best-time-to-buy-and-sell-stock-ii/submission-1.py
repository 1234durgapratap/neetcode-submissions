#using DP
class Solution:
    def maxProfit(self, p: List[int]) -> int:
        dp = [0]*len(p)
        for i in range(0, len(p)):
            for j in range(0, i) :
                #where can we come to current place and have the max profit 
                dp[i] = max(dp[j], p[i] - p[j] + dp[j])
        return dp[-1]