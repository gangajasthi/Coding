class Solution:
    def integerBreak(self, n: int) -> int:
        if n==2:
            return 1
        if n==3:
            return 2
        c=n//3
        if n%3==0:
            return 3**c
        elif n%3==1:
            return (3**(c-1))*4
        else:
            return (3**c)*2