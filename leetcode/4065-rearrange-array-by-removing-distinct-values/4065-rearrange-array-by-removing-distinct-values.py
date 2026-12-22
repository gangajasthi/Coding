class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        fre={}
        for i in range(len(nums)):
            if nums[i] not in fre:
                fre[nums[i]]=1
            else:
                fre[nums[i]]+=1
        ans=[]
        while True:
            temp=[]
            for x in fre:
                if fre[x]>0:
                    temp.append(x)
                    fre[x]-=1
            if len(temp)==0:
                break
            temp.sort()
            ans=ans+temp
        return ans