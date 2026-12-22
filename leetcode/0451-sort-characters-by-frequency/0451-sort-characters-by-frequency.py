class Solution:
    def frequencySort(self, s: str) -> str:
        fre={}
        for i in range(len(s)):
            if s[i] not in fre:
                fre[s[i]]=1
            else:
                fre[s[i]]+=1
        d=dict(sorted(fre.items(),key=lambda x:x[1],reverse=True))
        t=list(d.keys())
        k=list(d.values())
        m=[]
        for i in range(len(k)):
            m.append(t[i]*k[i])
        return "".join(m)
        