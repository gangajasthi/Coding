class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        s=0
        prod=1
        while n>0:
            prod*=n%10
            s+=n%10
            n//=10
        return prod-s