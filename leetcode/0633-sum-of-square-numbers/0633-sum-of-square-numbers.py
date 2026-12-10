class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        l=0
        r=math.isqrt(c)
        while l<=r:
            cs=l*l+r*r
            if cs==c:
                return True
            elif cs<c:
                l+=1
            else:
                r-=1
        return False
