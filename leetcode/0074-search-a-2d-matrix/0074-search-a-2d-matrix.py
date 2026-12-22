class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        l=0
        r=m*n-1
        while l<=r:
            m=(l+r)//2
            ro=m//n
            co=m%n
            if matrix[ro][co]==target:
                return True
            elif matrix[ro][co]<target:
                l=m+1
            else:
                r=m-1
        return False