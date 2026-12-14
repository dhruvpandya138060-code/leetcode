class Solution:
    def specialGrid(self, n: int) -> List[List[int]]:

        def build(n):
            if n == 0:
                return [[0]]

            size = 2 ** n
            half = size // 2
            block = half * half

            small = build(n - 1)

            grid = [[0] * size for _ in range(size)]

            for i in range(half):
                for j in range(half):

                    # Top-right: smallest values
                    grid[i][j + half] = small[i][j]

                    # Bottom-right
                    grid[i + half][j + half] = small[i][j] + block

                    # Bottom-left
                    grid[i + half][j] = small[i][j] + 2 * block

                    # Top-left: largest values
                    grid[i][j] = small[i][j] + 3 * block

            return grid

        return build(n)
