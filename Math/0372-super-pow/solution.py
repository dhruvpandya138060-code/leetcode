class Solution:
    def superPow(self, a: int, b: List[int]) -> int:

        MOD = 1337

        result = 1
        a %= MOD

        for digit in b:
            result = pow(result, 10, MOD)
            result = (result * pow(a, digit, MOD)) % MOD

        return result
