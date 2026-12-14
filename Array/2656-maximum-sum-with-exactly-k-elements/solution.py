class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        maximum = max(nums)
        ans = 0

        for i in range(k):
            ans += maximum
            maximum += 1

        return ans
