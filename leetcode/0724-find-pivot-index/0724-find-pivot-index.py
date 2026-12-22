class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        ans=-1
        l=0
        tot=sum(nums)
        for i in range(len(nums)):
            r=tot-l-nums[i]
            if l==r:
                ans=i
                return ans
            l+=nums[i]
        return ans