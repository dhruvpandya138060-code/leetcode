class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        def distance(point):
            return point[0] * point[0] + point[1] * point[1]

        left = 0
        right = len(points) - 1

        while left <= right:

            pivot = distance(points[(left + right) // 2])

            low = left
            mid = left
            high = right

            # 3-way partition
            while mid <= high:

                d = distance(points[mid])

                if d < pivot:
                    points[low], points[mid] = points[mid], points[low]
                    low += 1
                    mid += 1

                elif d > pivot:
                    points[mid], points[high] = points[high], points[mid]
                    high -= 1

                else:
                    mid += 1

            if k <= low:
                right = low - 1

            elif k > high + 1:
                left = high + 1

            else:
                return points[:k]

        return points[:k]
