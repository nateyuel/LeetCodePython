class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        idexes = {num:idx for idx, num in enumerate(nums)}

        for (curr_num, rep_num) in operations:
            idx = idexes[curr_num]
            nums[idx] = rep_num
            idexes[rep_num] = idx
            
        return nums