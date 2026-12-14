class Solution:
    def diagonalSort(self, mat: list[list[int]]) -> list[list[int]]:
        fre={}
        n=len(mat)
        m=len(mat[0])
        for i in range(n):
            for j in range(m):
                key=i-j
                if key not in fre:
                    fre[key]=[]
                fre[key].append(mat[i][j])
        for key in fre:
            fre[key].sort()
        for i in range(n):
            for j in range(m):
                key=i-j
                mat[i][j]=fre[key].pop(0)
        return mat