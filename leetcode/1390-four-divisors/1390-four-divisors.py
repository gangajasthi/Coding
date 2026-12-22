import math
class Solution:
    def sumFourDivisors(self, nums: list[int]) -> int:
        ans=0
        for i in range(len(nums)):
            n=nums[i]
            c,s=2,1+n
            for j in range(2,int(math.sqrt(n))+1):
                if n%j==0:
                    c+=1
                    s+=j
                    if j!=n//j:
                        c+=1
                        s+=(n//j)
            if c==4:
                ans+=s
        return ans


