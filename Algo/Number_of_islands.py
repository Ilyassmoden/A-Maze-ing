from typing import List



class Solution:
    def is_1(self,grid : list[list[str]],row_n:int ,col_n:int) -> int:
        if row_n < 0 or row_n >= len(grid):
            return 0
        
        if col_n < 0 or col_n >= len(grid[row_n]):
            return 0
        
        if(row_n < len(grid) - 1 and grid[row_n + 1][col_n] == '1'):
            grid[row_n][col_n] = '0'
            self.is_1(grid,row_n + 1,col_n)

        if(col_n < len(grid[row_n]) - 1 and grid[row_n][col_n + 1] == '1'):
            grid[row_n][col_n] = '0'
            self.is_1(grid,row_n,col_n + 1)

        if(row_n > 0 and grid[row_n -1][col_n] == '1'):
                grid[row_n][col_n] = '0'
                self.is_1(grid,row_n - 1,col_n)

        if(col_n > 0 and grid[row_n][col_n - 1] == '1'):
            grid[row_n][col_n] = '0'
            self.is_1(grid,row_n,col_n - 1)
        else:
            grid[row_n][col_n] = '0'
    def numIslands(self, grid: List[List[str]]) -> int:
        count : int = 0
        for row_n ,row in enumerate(grid):
            for cell_n ,cell in enumerate(row):
                if cell == '1':
                   count += 1 
                   self.is_1(grid, row_n, cell_n)
        return count
        

def main():

    grid = [
    ["1", "1", "0", "0", "1", "0"],
    ["0", "1", "1", "0", "1", "0"],
    ["0", "0", "1", "0", "0", "0"],
    ["1", "0", "0", "1", "1", "0"],
    ["1", "1", "0", "0", "1", "0"],
    ["0", "0", "0", "1", "0", "1"]
]

    solution = Solution()
    result = solution.numIslands(grid)

    print("Number of islands:", result)


if __name__ == "__main__":
    main()