class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n<10:
            return False
        c=0
        i=10
        while n>=i:
            n-=i
            i-=1
            c+=1
        if c%2==1:
            return True
        return False