class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        fre={}
        k=[]
        paragraph=paragraph.lower()
        for ch in "!?',;.":
            paragraph=paragraph.replace(ch," ")
        wrd=paragraph.split()
        for i in range(len(wrd)):
            if wrd[i] not in fre:
                fre[wrd[i]]=1
            else:
                fre[wrd[i]]+=1
        d=dict(sorted(fre.items(),key=lambda x:x[1],reverse=True))
        k=list(d.keys())
        for i in range(len(k)):
            if k[i] not in banned:
                return k[i]
        
            # if fre[wrd[i]]>1:
            #     k.append(wrd[i])

        # m=[]
        # for i in range(len(k)):
        #     if banned!=k[i]:
        #         m.append(k[i])
        # return "".join(m)
        