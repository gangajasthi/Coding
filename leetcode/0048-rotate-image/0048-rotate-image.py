class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        for i in range(len(matrix)):
            for j in range(i+1,len(matrix)):
                matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
        for i in range(len(matrix)):
            matrix[i].reverse()
        return matrix
        # for i in range(len(matrix)):
        #     b=len(matrix)-1
        #     for j in range(len(matrix[0])):
        #         if j<b:
        #             matrix[i][j],matrix[i][b]=matrix[i][b],matrix[i][j]
        #             b-=1
        