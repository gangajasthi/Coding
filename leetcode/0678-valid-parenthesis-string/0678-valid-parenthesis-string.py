class Solution:
    def checkValidString(self, s: str) -> bool:
        l,m=0,0
        for ch in s:
            if ch=='(':
                l+=1
                m+=1
            elif ch==')':
                l-=1
                m-=1
            else:
                l-=1
                m+=1
            if m<0:
                return False
            if l<0:
                l=0
        return l==0
