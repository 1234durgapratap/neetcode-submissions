class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows_set={}
        cols_set={}
        grid_set: dict[tuple[int,int],set] ={}
        #checking duplicates horizontally / in a row
        for row in range(9):
            for col in range(9):
                ele=board[row][col]
                if ele!='.':
                    if rows_set.get(ele,0):
                        return False
                    rows_set[ele]=1
            rows_set.clear()
        #checking duplicates vertically / in a col
        for col in range(9):
            for row in range(9):
                ele=board[row][col]
                if ele!='.':
                    if cols_set.get(ele,0):
                        return False
                    cols_set[ele]=1
            cols_set.clear()
        #checking duplicates in a 3X3 grid
        for row in range(9):
            for col in range(9):
                ele=board[row][col]
                if ele =='.':
                    continue
                index=(row//3,col//3)
                if index not in grid_set:
                    grid_set[index]=set()
                if ele in grid_set[index]:
                    return False
                grid_set[index].add(ele)
        return True