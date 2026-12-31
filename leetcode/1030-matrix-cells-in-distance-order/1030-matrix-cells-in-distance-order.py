class Solution:
    def allCellsDistOrder(self, rows: int, cols: int, rCenter: int, cCenter: int) -> list[list[int]]:
        ans=[]
        for i in range(rows):
            for j in range(cols):
                dis=abs(i-rCenter)+abs(j-cCenter)
                ans.append([dis,i,j])
        ans.sort()
        res=[]
        for d,i,j in ans:
            res.append([i,j])
        return res
