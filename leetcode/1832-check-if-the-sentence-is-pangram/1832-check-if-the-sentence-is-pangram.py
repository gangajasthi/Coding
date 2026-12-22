class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        sent=set(sentence)
        m=sorted(sent)
        n="".join(m)
        if "abcdefghijklmnopqrstuvwxyz"==n.strip():
            return True
        else:
            return False