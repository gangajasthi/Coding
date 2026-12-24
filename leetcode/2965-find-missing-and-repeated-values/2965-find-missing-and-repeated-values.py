class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        fre={}
        ans=0
        res=[]
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] not in fre:
                    fre[grid[i][j]]=1
                else:
                    fre[grid[i][j]]+=1
                if fre[grid[i][j]]>1:
                    ans=grid[i][j]
        s=0
        n=len(grid)*len(grid)
        for i in range(1,n+1):
            s+=i
        k=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                k+=grid[i][j]
        t=abs(s-k+ans)
        res.append(ans)
        res.append(t)
        return res
        
