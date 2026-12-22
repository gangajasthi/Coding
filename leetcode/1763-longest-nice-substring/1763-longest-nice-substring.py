class Solution:
    def longestNiceSubstring(self, s: str) -> str:
       res=""
       for i in range(len(s)):
        for j in range(i+1,len(s)+1):
            k=s[i:j]
            ans=True
            for ch in k:
                if ch.lower() not in k or ch.upper() not in k:
                    ans=False
                    break
            if ans and len(k)>len(res):
                res=k
       return res

        