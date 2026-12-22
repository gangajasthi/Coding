class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        fre={}
        for i in range(len(nums)):
            if nums[i] not in fre:
                fre[nums[i]]=1
            else:
                fre[nums[i]]+=1
        k=[]
        for i in range(len(nums)):
            if fre[nums[i]]==1:
                k.append(nums[i])
        return sum(k)