class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        fre={}
        ans=0
        l=0
        for r in range(len(fruits)):
            if fruits[r] not in fre:
                fre[fruits[r]]=1
            else:
                fre[fruits[r]]+=1
            while len(fre)>2:
                fre[fruits[l]]-=1
                if fre[fruits[l]]==0:
                    del fre[fruits[l]]
                l+=1
            ans=max(ans,r-l+1)
        return ans