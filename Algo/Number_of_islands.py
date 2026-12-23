from typing import List



class Solution:
    def is_1(self,grid : list[list[str]],row_n,col_n) -> int:
        if((row_n > len(grid) - 1 or row_n < 0 ) 
           and (col_n > len(grid[row_n]) or col_n < 0 )):
            return 0
        if(row_n < len(grid) - 1):
            self.is_1(grid,row_n + 1,col_n)
        if(row_n > 1):
            self.is_1(grid,row_n - 1,col_n)
        if(col_n < len(grid[row_n]) -1):
            self.is_1(grid,row_n,col_n + 1)
        if(col_n > 1):
            self.is_1(grid,row_n,col_n - 1)
        
    def numIslands(self, grid: List[List[str]]) -> int:
        count : int = 0
        for row in grid:
            for cell in row:
                if(cell == 1):
                   count += 1
                   self.is_1(grid,row,cell)
        return count
        

def main():
    grid = [
        ["1", "1", "0"],
        ["0", "1", "0"],
        ["0", "0", "1"]
    ]

    solution = Solution()
    result = solution.numIslands(grid)

    print("Number of islands:", result)


if __name__ == "__main__":
    main()