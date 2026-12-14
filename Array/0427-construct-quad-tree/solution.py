class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':

        def build(row, col, size):

            # Check if all values are the same
            first = grid[row][col]
            same = True

            for i in range(row, row + size):
                for j in range(col, col + size):
                    if grid[i][j] != first:
                        same = False
                        break

                if not same:
                    break

            # If all values are the same, create a leaf
            if same:
                return Node(first == 1, True)

            # Divide into 4 parts
            half = size // 2

            topLeft = build(row, col, half)
            topRight = build(row, col + half, half)
            bottomLeft = build(row + half, col, half)
            bottomRight = build(row + half, col + half, half)

            return Node(
                True,
                False,
                topLeft,
                topRight,
                bottomLeft,
                bottomRight
            )

        return build(0, 0, len(grid))
