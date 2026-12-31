class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        fre={}
        for i in range(len(edges)):
            for j in range(len(edges[0])):
                k=edges[i][j]
                if k not in fre:
                    fre[k]=1
                else:
                    fre[k]+=1
        for ch in fre:
            if fre[ch]==len(edges):
                m=ch
        return m