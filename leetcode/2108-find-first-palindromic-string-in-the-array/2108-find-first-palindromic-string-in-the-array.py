class Solution:
    def firstPalindrome(self, words: list[str]) -> str:
        res=""
        for ch in words:
            if ch==ch[::-1]:
                res+=ch
                break
        return res