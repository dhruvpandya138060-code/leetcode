class Solution:
    def longestSubstring(self, s: str, k: int) -> int:

        n = len(s)
        answer = 0

        # Try having 1 to 26 unique characters
        for unique_target in range(1, 27):

            count = [0] * 26
            left = 0
            right = 0

            unique = 0
            at_least_k = 0

            while right < n:

                index = ord(s[right]) - ord('a')

                if count[index] == 0:
                    unique += 1

                count[index] += 1

                if count[index] == k:
                    at_least_k += 1

                right += 1

                # Too many unique characters
                while unique > unique_target:

                    index = ord(s[left]) - ord('a')

                    if count[index] == k:
                        at_least_k -= 1

                    count[index] -= 1

                    if count[index] == 0:
                        unique -= 1

                    left += 1

                # Every character appears at least k times
                if unique == unique_target and unique == at_least_k:
                    answer = max(answer, right - left)

        return answer
        
