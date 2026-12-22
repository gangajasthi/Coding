class Solution:
    def isThree(self, n: int) -> bool:
        c=2
        if n==1 or n==2:
            return False
        for i in range(2,int(math.sqrt(n))+1):
            if n%i==0:
                if i==n//i:
                    c+=1
                else:
                    c+=2
        return c==3