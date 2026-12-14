class Solution:
    def wiggleSort(self, nums: List[int]) -> None:

        nums.sort()

        n = len(nums)
        mid = (n + 1) // 2

        small = nums[:mid][::-1]
        large = nums[mid:][::-1]

        i = 0

        for j in range(len(small)):
            nums[i] = small[j]
            i += 1

            if i < n:
                nums[i] = large[j] if j < len(large) else None
                i += 1
