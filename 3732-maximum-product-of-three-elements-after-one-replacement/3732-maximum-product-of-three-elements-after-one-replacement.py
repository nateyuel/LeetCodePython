class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums = sorted(list(abs(num) for num in nums))

        return abs(nums[-1] * nums[-2] * 10**5)
