class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        fre={}
        for i in range(len(nums)):
            if nums[i] in fre:
                fre[nums[i]]+=1
            else:
                fre[nums[i]]=1
        for value in fre.values():
            prime=True
            for i in range(2,value):
                if value%i==0:
                    prime=False
                    break
            if prime and value>1:
                return True
        return False
