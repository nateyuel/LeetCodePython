class Solution:
    def isPalindromic(self, s: str) -> bool:
        binr = ""

        for ch in s:
            ascii_val = ord(ch)
            binr += format(ascii_val, "08b")

        i, j = 0, len(binr) - 1

        while i < j:
            if binr[i] != binr[j]:
                return False
            i += 1
            j -= 1

        return True
