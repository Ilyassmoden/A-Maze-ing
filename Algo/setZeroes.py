class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        col_s = set()
        row_s = set()
        M, N = len(matrix) , len(matrix[0])
        for row_n in range(M):
           for cell_n in range(N):
               if(matrix[row_n][cell_n] == 0):
                    col_s.add(cell_n)
                    row_s.add(row_n)
                    
        
        for row_n in range(M):
            for cell_n in range(N):
                if row_n in row_s or cell_n in col_s:
                    matrix[row_n][cell_n] = 0
def main():

    grid = [
       [0,1,2,0],[3,4,5,2],[1,3,1,5]
    ]

    solution = Solution()
    solution.setZeroes(grid)

    for row in grid:
        print(row)


if __name__ == "__main__":
    main()