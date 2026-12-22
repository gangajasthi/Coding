class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        fre={}
        fund=False
        for i in range(len(nums)):
            if nums[i] not in fre:
                fre[nums[i]]=1
            else:
                fre[nums[i]]+=1
            if fre[nums[i]]>1:
                fund=True
                break
        if fund:
            return True
        return False