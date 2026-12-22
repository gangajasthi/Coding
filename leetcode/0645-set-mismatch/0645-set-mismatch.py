class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        dup=[]
        uni=[]
        for i in range(len(nums)):
            if nums[i] not in dup:
                dup.append(nums[i])
            else:
                uni.append(nums[i])
        for i in range(1,len(nums)+1):
            if i not in dup:
                uni.append(i)
        return uni