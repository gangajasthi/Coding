class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        k=""
        for ch in words:
            k+=ch
            if k==s:
                return True
            if len(k)>len(s):
                return False
        return False