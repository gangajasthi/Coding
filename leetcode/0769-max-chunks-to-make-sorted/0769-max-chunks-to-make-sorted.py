class Solution:
    def maxChunksToSorted(self, arr: list[int]) -> int:
        mx=0
        c=0
        for i in range(len(arr)):
            mx=max(arr[i],mx)
            if mx==i:
                c+=1
        return c