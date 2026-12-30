class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        fre={}
        for ch in ransomNote:
            if ch not in fre:
                fre[ch]=1
            else:
                fre[ch]+=1
        fre2={}
        for ch in magazine:
            if ch not in fre2:
                fre2[ch]=1
            else:
                fre2[ch]+=1
        for ch in fre:
            if ch not in fre2 or fre[ch]>fre2[ch]:
                return False
        return True