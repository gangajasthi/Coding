class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        a=[[0]*n for i in range(n)]
        x=1
        l,r=0,len(a[0])-1
        t,b=0,len(a)-1
        while l<=r and t<=b:
            for i in range(l,r+1):
                a[t][i]=x
                x+=1
            t+=1
            for i in range(t,b+1):
                a[i][r]=x
                x+=1
            r-=1
            if t<=b:
                for i in range(r,l-1,-1):
                    a[b][i]=x
                    x+=1
                b-=1
            if l<=r:
                for i in range(b,t-1,-1):
                    a[i][l]=x
                    x+=1
                l+=1
        return a


                
        
