class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        fre={}
        for i in range(len(nums)):
            if nums[i] in fre:
                if i-fre[nums[i]]<=k:
                    return True
            fre[nums[i]]=i
        return False