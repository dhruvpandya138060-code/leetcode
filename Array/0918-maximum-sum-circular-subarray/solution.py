class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:

        total = 0

        max_sum = nums[0]
        current_max = 0

        min_sum = nums[0]
        current_min = 0

        for num in nums:

            # Maximum subarray (Kadane's algorithm)
            current_max = max(num, current_max + num)
            max_sum = max(max_sum, current_max)

            # Minimum subarray
            current_min = min(num, current_min + num)
            min_sum = min(min_sum, current_min)

            total += num

        # If all numbers are negative,
        # total - min_sum would incorrectly give 0.
        if max_sum < 0:
            return max_sum

        return max(max_sum, total - min_sum)
