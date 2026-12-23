class Solution:
    def largestLocal(self, grid: list[list[int]]) -> list[list[int]]:
        mat=[[0]*(len(grid)-2) for _ in range(len(grid)-2)]
        for x in range(len(grid)-2):
            for y in range(len(grid[0])-2):
                i=x+1
                j=y+1
                mat[x][y]=max([grid[i-1][j-1],grid[i-1][j],grid[i-1][j+1],
                               grid[i][j-1],grid[i][j],grid[i][j+1],
                               grid[i+1][j-1],grid[i+1][j],grid[i+1][j+1]])
        return mat
                