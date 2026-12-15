class Solution:
    def maxPower(self, s: str) -> int:
        result = 0
        curr = 1
        n = len(s)

        for idx in range(1, n):
            if s[idx] == s[idx - 1]:
                curr += 1
            else:
                result = max(result, curr)
                curr = 1
        
        result = max(result, curr)

        return result 