class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx = 0
        n = len(s)
        
        for word in words:
            for ch in word:
                if idx < n and ch == s[idx]:
                    idx += 1
                else:
                    return False

            if idx == n:
                return True

        return False