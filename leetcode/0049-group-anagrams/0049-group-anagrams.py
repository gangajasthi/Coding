class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        fre={}
        for ch in strs:
            k="".join(sorted(ch))
            if k not in fre:
                fre[k]=[]
            fre[k].append(ch)
        return list(fre.values())