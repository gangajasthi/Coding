class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        mn=float('inf')
        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            l,r=i+1,len(nums)-1
            while l<r:
                t=nums[i]+nums[l]+nums[r]
                if abs(t-target)<abs(mn-target):
                    mn=t
                if t<target:
                    l+=1
                elif t>target:
                    r-=1
                else:
                    return t
        return mn
            
