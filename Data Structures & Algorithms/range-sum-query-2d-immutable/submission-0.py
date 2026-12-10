#using 2D matrix
class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        rows=len(matrix)
        cols=len(matrix[0])
        self.arr=[[0]*(cols+1) for _ in range(rows+1)]
        for row in range(1,rows+1):
            for col in range(1,cols+1):
                self.arr[row][col]= self.arr[row-1][col]+ self.arr[row][col-1]-self.arr[row-1][col-1]+matrix[row-1][col-1]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        ans = self.arr[row2+1][col2+1] - self.arr[row1][col2+1] - self.arr[row2+1][col1] + self.arr[row1][col1]
        return ans

# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)