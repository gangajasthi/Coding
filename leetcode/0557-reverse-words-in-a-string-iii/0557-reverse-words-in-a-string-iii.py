class Solution:
    def reverseWords(self, s: str) -> str:
        word=s.split()
        k=[]
        for ch in word:
            k.append(ch[::-1])
        return " ".join(k)
        