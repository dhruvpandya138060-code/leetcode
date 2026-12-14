class Solution:
    def longestNiceSubstring(self, s: str) -> str:

        def solve(s):

            if len(s) < 2:
                return ""

            chars = set(s)

            for i, ch in enumerate(s):

                if ch.swapcase() not in chars:

                    left = solve(s[:i])
                    right = solve(s[i + 1:])

                    if len(left) >= len(right):
                        return left
                    else:
                        return right

            # Every character has both cases
            return s

        return solve(s)
