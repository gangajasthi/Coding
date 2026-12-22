class Solution:
    def reverseWords(self, s: str) -> str:
        word=s.split()
        k=""
        for i in range(len(word)-1,-1,-1):
            k+=word[i]+" "
        return ("".join(k)).strip()
            
