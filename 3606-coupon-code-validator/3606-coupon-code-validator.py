class Solution:
    def validateCoupons(self, code: List[str], businessLine: List[str], isActive: List[bool]) -> List[str]:
        priority = {
            "electronics": 0,
            "grocery": 1,
            "pharmacy": 2,
            "restaurant": 3
        }

        result = []
        n = len(code)

        for idx in range(n):
            if businessLine[idx] not in priority or not isActive[idx] or not code[idx]:
                continue

            if all(ch.isalnum() or ch == "_" for ch in code[idx]):
                result.append((priority[businessLine[idx]], code[idx]))

        result.sort()

        return [item[1] for item in result]