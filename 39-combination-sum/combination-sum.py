
class Solution:
    def combinationSum(self, candidates, target):
        result = []
        current = []

        def solve(index, total):
            if total == target:
                result.append(current[:])
                return

            if index >= len(candidates) or total > target:
                return

            # Include current element
            current.append(candidates[index])
            solve(index, total + candidates[index])

            # Remove current element
            current.pop()

            # Exclude current element
            solve(index + 1, total)

        solve(0, 0)
        return result
