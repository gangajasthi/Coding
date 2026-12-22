class Solution:
    def alternateDigitSum(self, n: int) -> int:
        t=str(n)
        a=list(map(int,t))
        s1,s2=0,0
        for i in range(len(a)):
            if i%2==0:
                s1+=a[i]
            else:
                s2+=a[i]
        return s1-s2