class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        fre={}
        fnd=True
        for i in range(len(arr)):
            if arr[i] not in fre:
                fre[arr[i]]=1
            else:
                fre[arr[i]]+=1
        s=[]
        for value in fre.values():
            if value in s:
                return False
            s.append(value)
        return True
                