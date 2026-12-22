class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        fre={}
        a=[]
        for i in range(len(nums)):
            if nums[i] not in fre:
                fre[nums[i]]=1
            else:
                fre[nums[i]]+=1
            if fre[nums[i]]>1:
                a.append(nums[i])
        return a