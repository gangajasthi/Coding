class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        fre={}
        n=len(nums)
        for i in range(len(nums)):
            if nums[i] not in fre:
                fre[nums[i]]=1
            else:
                fre[nums[i]]+=1
        # d=dict(sorted(fre.items(),key=lambda x:x[1],reverse=True))
        # k=list(d.items())
        # if (k[0][1]>n//2):
        #     return k[0][0]
        return max(fre,key=fre.get)
