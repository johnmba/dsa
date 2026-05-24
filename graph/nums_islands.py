
class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        # TODO: Implement O(M * N) grid traversal with recursive DFS here
        
        if not grid:
            return 0
        
        island_count = 0
        
        def dfs(r, c):
            if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]) or grid[r][c] == "0":
                return
            
            grid[r][c] = "0"
            
            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)
            
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    dfs(r=r, c=c)
                    island_count+=1
        return island_count

# 🧪 LOCAL TURING TEST RUNNER
if __name__ == "__main__":
    sol = Solution()
    
    # Test 1: Single giant island
    grid1 = [
        ["1","1","1","1","0"],
        ["1","1","0","1","0"],
        ["1","1","0","0","0"],
        ["0","0","0","0","0"]
    ]
    assert sol.numIslands(grid1) == 1, "Failed Test 1"
    
    # Test 2: Multiple distinct islands
    grid2 = [
        ["1","1","0","0","0"],
        ["1","1","0","0","0"],
        ["0","0","1","0","0"],
        ["0","0","0","1","1"]
    ]
    assert sol.numIslands(grid2) == 3, "Failed Test 2"
    
    # Test 3: Edge Case - Completely Empty Water
    grid3 = [["0","0"],["0","0"]]
    assert sol.numIslands(grid3) == 0, "Failed Test 3"
    
    print("✨ Fantastic! Your DFS matrix traversal successfully cleared the Turing suite.")
