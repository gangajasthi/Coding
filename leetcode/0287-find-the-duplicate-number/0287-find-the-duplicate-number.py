class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        fre={}
        for i in range(len(nums)):
            if nums[i] in fre:
                fre[nums[i]]+=1
            else:
                fre[nums[i]]=1
            if fre[nums[i]]>1:
                return nums[i]