class Solution:
    def deleteGreatestValue(self, grid: list[list[int]]) -> int:
        s=0
        c=len(grid[0])
        for _ in range(c):
            k=[]
            for row in grid:
                m=max(row)
                k.append(m)
                row.remove(m)
            s+=max(k)
        return s

