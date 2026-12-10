class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        a=list(str(n))
        for i in range(len(a)-1,0,-1):
            if a[i-1]>a[i]:
                a[i-1]=str(int(a[i-1])-1)
                for j in range(i,len(a)):
                    a[j]='9'
        return int("".join(a))
        