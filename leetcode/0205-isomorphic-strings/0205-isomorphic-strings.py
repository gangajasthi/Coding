class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        fre1={}
        fre2={}
        for i in range(len(s)):
            if s[i] in fre1:
                if fre1[s[i]]!=t[i]:
                    return False
            fre1[s[i]]=t[i]
            if t[i] in fre2:
                if fre2[t[i]]!=s[i]:
                    return False
            fre2[t[i]]=s[i]
        return True