class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        
        rows, cols = len(grid), len(grid[0])
        islands = 0
        
        def dfs(r: int, c: int) -> None:
            # Проверяем выход за границы или воду
            if (r < 0 or r >= rows or 
                c < 0 or c >= cols or 
                grid[r][c] != '1'):
                return
            
            # Помечаем клетку как посещённую
            grid[r][c] = '0'
            
            # Рекурсивно обходим соседние клетки
            dfs(r + 1, c)  # вниз
            dfs(r - 1, c)  # вверх
            dfs(r, c + 1)  # вправо
            dfs(r, c - 1)  # влево
        
        # Обходим все клетки сетки
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    islands += 1
                    dfs(r, c)  # затапливаем весь остров
        
        return islands


if __name__ == "__main__":
    solution = Solution()
    
    grid1 = [
        ["1","1","1","1","0"],
        ["1","1","0","1","0"],
        ["1","1","0","0","0"],
        ["0","0","0","0","0"]
    ]
    print(solution.numIslands(grid1)) 
    
    grid2 = [
        ["1","1","0","0","0"],
        ["1","1","0","0","0"],
        ["0","0","1","0","0"],
        ["0","0","0","1","1"]
    ]
    print(solution.numIslands(grid2))  