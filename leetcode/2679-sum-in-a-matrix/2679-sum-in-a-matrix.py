class Solution:
    def matrixSum(self, nums: List[List[int]]) -> int:
        for row in nums:
            row.sort()
        s=0
        for i in range(len(nums[0])):
            cmx=nums[0][i]
            for j in range(len(nums)):
                if nums[j][i]>cmx:
                    cmx=nums[j][i]
            s+=cmx
        return s