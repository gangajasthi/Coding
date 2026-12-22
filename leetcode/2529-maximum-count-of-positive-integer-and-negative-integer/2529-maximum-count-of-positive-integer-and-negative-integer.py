class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        pc=0
        nc=0
        for i in range(len(nums)):
            if nums[i]<0:
                nc+=1
            elif nums[i]>0:
                pc+=1
        return max(nc,pc)