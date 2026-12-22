class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        fre={}
        for i in range(len(nums)):
            if nums[i] not in fre:
                fre[nums[i]]=1
            else:
                fre[nums[i]]+=1
        d=dict(sorted(fre.items(),key=lambda x:(x[1],-x[0])))
        t=list(d.keys())
        k=list(d.values())
        m=[]
        for i in range(len(k)):
            m+=[t[i]]*k[i]
        return m