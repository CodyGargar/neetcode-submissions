class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        islandsize = 0
        
        def dfs(x, y):
            if(x >= 0 and x < len(grid) and y >= 0 and y < len(grid[0])):
                if grid[x][y] == 1:
                    grid[x][y] = 0
                    return 1 + dfs(x+1, y) + dfs(x-1, y) + dfs(x, y+1) + dfs(x, y-1)
            return 0


        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if(grid[x][y] == 1):
                    #print("1 detected")
                    size = dfs(x,y)
                    if size > islandsize:
                        islandsize = size

        return islandsize
