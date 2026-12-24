class Solution:
    def isBalanced(self, num: str) -> bool:
        even_sum = 0
        odd_sum = 0

        for idx, digit in enumerate(num):
            if idx % 2 == 0:
                odd_sum += int(digit)
            else:
                even_sum += int(digit)
        
        return even_sum == odd_sum