class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        ans=[]
        for i in range(len(matrix)):
            r=matrix[i]
            mn=min(r)
            j=r.index(mn)
            col=[]
            for k in range(len(matrix)):
                col.append(matrix[k][j])
            mx=max(col)
            if mn==mx:
                ans.append(mx)
        return ans