class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        n=len(nums)
        a=[0]*(2*len(nums))
        for i in range(len(nums)):
            a[i]=nums[i]
            a[i+n]=nums[i-n]
        return a