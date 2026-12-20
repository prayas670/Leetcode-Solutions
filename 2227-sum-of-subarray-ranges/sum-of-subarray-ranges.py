class Solution:
    def subArrayRanges(self, nums):
        total = 0
        n = len(nums)

        for i in range(n):
            minimum = nums[i]
            maximum = nums[i]

            for j in range(i, n):
                if nums[j] < minimum:
                    minimum = nums[j]

                if nums[j] > maximum:
                    maximum = nums[j]

                total += maximum - minimum

        return total