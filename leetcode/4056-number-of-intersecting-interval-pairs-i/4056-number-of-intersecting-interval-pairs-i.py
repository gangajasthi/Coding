class Solution:
    def countIntersectingIntervals(self, intervals: list[list[int]]) -> int:
        cnt=0
        for i in range(len(intervals)):
            for j in range(i+1,len(intervals)):
                a=intervals[i][0]
                b=intervals[i][1]
                c=intervals[j][0]
                d=intervals[j][1]
                if a<=d and c<=b:
                    cnt+=1
        return cnt