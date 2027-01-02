class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for i in range(len(s)):
            if s[i].isdigit():
                if s[i] not in a:
                    a.append(s[i])
        a.sort(reverse=True)
        if len(a)>=2 and a[0]>a[1]:
            ans=a[1]
        else:
            ans=-1
        return int(ans)
