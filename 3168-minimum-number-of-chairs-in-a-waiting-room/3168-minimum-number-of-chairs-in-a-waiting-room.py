class Solution:
    def minimumChairs(self, s: str) -> int:
        avail = 0
        needed = 0

        for ch in s:
            if ch == "E":
                if avail == 0:
                    needed += 1
                else:
                    avail -= 1
            else:
                avail += 1
        
        return needed