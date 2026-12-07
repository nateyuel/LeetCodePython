class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        result = 0
        hamsters = list(hamsters)
        n = len(hamsters)

        for idx in range(n):
            if hamsters[idx] == "H":
                if idx > 0 and hamsters[idx-1] == "F":
                    continue 
                elif idx < n - 1 and hamsters[idx + 1] == ".":
                    result += 1
                    hamsters[idx + 1] = "F"
                elif idx > 0 and hamsters[idx - 1] == ".":
                    result += 1
                    hamsters[idx - 1] = "F"
                else:
                    return -1

        return result  
