class Solution:
    def maxFreqSum(self, s: str) -> int:
        counter = Counter(s)
        con_max = 0
        vow_max = 0

        for ch, count in counter.items():
            if ch in ("a", "e", "i", "o", "u"):
                vow_max = max(vow_max, count)
            else:
                con_max = max(con_max, count)

        return vow_max + con_max
