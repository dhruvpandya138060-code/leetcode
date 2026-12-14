import heapq

class Solution:
    def kthLargestValue(self, matrix: List[List[int]], k: int) -> int:

        m = len(matrix)
        n = len(matrix[0])

        prefix = [[0] * (n + 1) for _ in range(m + 1)]

        heap = []

        for i in range(1, m + 1):
            for j in range(1, n + 1):

                prefix[i][j] = (
                    matrix[i - 1][j - 1]
                    ^ prefix[i - 1][j]
                    ^ prefix[i][j - 1]
                    ^ prefix[i - 1][j - 1]
                )

                heapq.heappush(heap, prefix[i][j])

                if len(heap) > k:
                    heapq.heappop(heap)

        return heap[0]
