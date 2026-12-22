class Solution:
    def numberOfSteps(self, num: int) -> int:
        c=0
        n=num
        while(n!=0):
            if num%2==0:
                num//=2
            else:
                num-=1
            c+=1
            n=num
        return c
            