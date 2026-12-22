class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        a=[]
        nums.sort()
        for i in range(0,len(nums)-1,2):
            a.append(min(nums[i],nums[i+1]))
        return sum(a)