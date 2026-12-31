class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        r=[]
        for row in mat:
            r.append(sum(row))
        fre={}
        for i in range(len(r)):
            if r[i] not in fre:
                fre[r[i]]=[]
            fre[r[i]].append(i)
        d=dict(sorted(fre.items()))
        ans=[]
        for ch in d:
            for i in range(len(fre[ch])):
                ans.append(d[ch][i])
        res=[]
        for i in range(len(ans)):
            if i<k:
                res.append(ans[i])
        return res

