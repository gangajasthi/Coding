class Solution:
    def minRotations(self, s: str) -> int:
        ans=0
        c=0
        for i in range(len(s)):
            t=int(s[i])
            d=abs(c-t)
            ans+=min(d,10-d)
            c=t
        return ans