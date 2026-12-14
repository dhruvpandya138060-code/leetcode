class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        target = len(nums) - k
        left = 0
        right = len(nums) - 1

        while left <= right:

            pivot = nums[(left + right) // 2]

            low = left
            mid = left
            high = right

            # 3-way partition
            while mid <= high:

                if nums[mid] < pivot:
                    nums[low], nums[mid] = nums[mid], nums[low]
                    low += 1
                    mid += 1

                elif nums[mid] > pivot:
                    nums[mid], nums[high] = nums[high], nums[mid]
                    high -= 1

                else:
                    mid += 1

            # nums[left:low]     < pivot
            # nums[low:high + 1] == pivot
            # nums[high + 1:right] > pivot

            if target < low:
                right = low - 1

            elif target > high:
                left = high + 1

            else:
                return nums[target]
