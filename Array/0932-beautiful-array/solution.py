class Solution:
    def beautifulArray(self, n: int) -> List[int]:

        result = [1]

        while len(result) < n:

            next_result = []

            # Generate odd numbers
            for x in result:
                value = 2 * x - 1

                if value <= n:
                    next_result.append(value)

            # Generate even numbers
            for x in result:
                value = 2 * x

                if value <= n:
                    next_result.append(value)

            result = next_result

        return result
