class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)

        for idx in range(n):
            if s[idx] == s[n - idx - 1]:
                return idx
        
        return - 1