class Solution:
    def findFarmland(self, grid: list[list[int]]) -> list[list[int]]:
        rows, cols = len(grid), len(grid[0])
        groups = []
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    r2, c2 = r, c
                    while r2 + 1 < rows and grid[r2 + 1][c] == 1: r2 += 1
                    while c2 + 1 < cols and grid[r][c2 + 1] == 1: c2 += 1
                    for i in range(r, r2 + 1): grid[i][c : c2 + 1] = [0] * (c2 - c + 1)
                    groups.append([r, c, r2, c2])
        return groups
