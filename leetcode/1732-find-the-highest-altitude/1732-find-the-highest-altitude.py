class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        k=[]
        k.append(0)
        ans=0
        for i in range(len(gain)):
            ans+=gain[i]
            k.append(ans)
        return max(k)
