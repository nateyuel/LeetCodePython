class Solution:
    def hasSpecialSubstring(self, s: str, k: int) -> bool:
        n = len(s)

        for idx in range(n - k + 1):
            if len(set(s[idx:idx+k])) == 1:
                if idx > 0 and s[idx] == s[idx - 1]:
                    continue
                if idx + k - 1 < n - 1 and s[idx + k - 1] == s[idx + k]:
                    continue  

                return True
        
        return False