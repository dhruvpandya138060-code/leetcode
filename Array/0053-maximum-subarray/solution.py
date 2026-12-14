class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current = nums[0]
        best = nums[0]
        for number in nums[1:]:
            current = max(number, current + number)
            best = max(best, current)
        return best
