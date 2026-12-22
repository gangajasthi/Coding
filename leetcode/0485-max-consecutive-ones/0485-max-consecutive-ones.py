class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        maxc=0
        c=0
        for i in range(len(nums)):
            if nums[i]==1:
                c+=1
            else:
                c=0
            if c>maxc:
                maxc=c
        return maxc