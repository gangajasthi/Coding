class Solution:
    def longestPalindrome(self, s: str) -> int:
        fre={}
        l,r,m=[],[],[]
        mxlen=0
        for i in range(len(s)):
            if s[i] not in fre:
                fre[s[i]]=1
            else:
                fre[s[i]]+=1
        for ch in fre:
            p=fre[ch]//2
            l.extend([ch]*p)
            r.extend([ch]*p)
            if fre[ch]%2==1:
                m.append(ch)
        # res="".join(l)+(m[0] if m else "")+"".join(r[::-1])
        mxlen=len(l)+len(r)+(1 if m else 0)
        return mxlen