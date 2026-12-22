class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        a=[]
        ans=0
        for i in range(n):
            a.append(start+2*i)
        for i in range(len(a)):
            ans^=a[i]
        return ans
