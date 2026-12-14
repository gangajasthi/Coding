class Solution:
    def numSpecial(self, mat: list[list[int]]) -> int:
        c=0
        for i in range(len(mat)):
            rs=0
            for j in range(len(mat[0])):
                if mat[i][j]==1:
                    rs=sum(mat[i])
                    cs=0
                    for k in range(len(mat)):
                        cs+=(mat[k][j])
                    if rs==1 and cs==1:
                        c+=1
        return c