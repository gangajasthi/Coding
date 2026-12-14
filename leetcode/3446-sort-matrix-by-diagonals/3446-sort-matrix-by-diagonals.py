class Solution:
    def sortMatrix(self, grid: List[List[int]]) -> List[List[int]]:
        fre={}
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                key=i-j
                if key not in fre:
                    fre[key]=[]
                fre[key].append(grid[i][j])
        for key in fre:
            if key>=0:
                fre[key].sort(reverse=True)
            else:
                fre[key].sort()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                key=i-j
                grid[i][j]=fre[key].pop(0)
        return grid