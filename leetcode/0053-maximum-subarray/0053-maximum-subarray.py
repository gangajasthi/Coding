class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        mxsum=nums[0]   
        cursum=nums[0]  
        for i in range(1,len(nums)):
            cursum=max(nums[i],cursum+nums[i])
            mxsum=max(cursum,mxsum)
        return mxsum