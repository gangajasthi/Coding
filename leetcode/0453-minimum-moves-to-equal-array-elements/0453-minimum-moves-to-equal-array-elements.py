class Solution:
    def minMoves(self, nums: list[int]) -> int:
        k=min(nums)
        c=0
        for i in range(len(nums)):
            c+=nums[i]-k
        return c