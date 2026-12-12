class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        mx=0
        for i in range(len(accounts)):
            s=0
            for j in range(len(accounts[0])):
                s+=accounts[i][j]
            mx=max(mx,s)
        return mx