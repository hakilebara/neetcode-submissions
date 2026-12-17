class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        I want to return the number of clusters of connected ones in a 2d grid
        I am going to use a DFS algorithm

        First I will have an outer loop go through every cell of the grid
            if a cell is valid and not yet visited:
                it is an island
                incr result by one
                run dfs on the cell to visit all its neighbours
        return result counter
        """
        visited = set()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        result = 0

        rows = len(grid)
        cols = len(grid[0])

        def dfs(r, c):
            if not (0 <= c < cols and 0 <= r < rows):
                return
            if grid[r][c] != "1":
                return
            if (r,c) in visited:
                return

            visited.add((r,c))
            for dr, dc in directions:
                dfs(r + dr, c + dc)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited:
                    result += 1
                    dfs(r, c)
        return result