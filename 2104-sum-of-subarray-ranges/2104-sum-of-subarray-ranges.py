class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        result = 0
        n = len(nums)

        for i in range(n):
            minimum = maximum = nums[i]

            for j in range(i + 1, n):
                minimum = min(minimum, nums[j])
                maximum = max(maximum, nums[j])

                result += maximum - minimum

        return result
