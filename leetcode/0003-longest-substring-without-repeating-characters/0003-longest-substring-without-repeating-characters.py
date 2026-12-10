class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        fre={}
        l=0
        mxlen=0
        for r in range(len(s)):
            if s[r] in fre and fre[s[r]]>=l:
                l=fre[s[r]]+1
            fre[s[r]]=r
            mxlen=max(mxlen,r-l+1)
        return mxlen