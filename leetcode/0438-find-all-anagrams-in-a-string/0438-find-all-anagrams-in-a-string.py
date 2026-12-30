class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        m=sorted(p)
        n=len(m)
        a=[]
        for i in range(len(s)-n+1):
            t=s[i:i+n]
            if sorted(t)==m:
                a.append(i)
        return a