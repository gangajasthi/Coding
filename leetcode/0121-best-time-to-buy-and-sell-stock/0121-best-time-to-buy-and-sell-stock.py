class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        ans=0
        mini=prices[0]
        for i in range(1,len(prices)):
            if prices[i]<mini:
                mini=prices[i]
            ans=max(ans,prices[i]-mini)
        return ans