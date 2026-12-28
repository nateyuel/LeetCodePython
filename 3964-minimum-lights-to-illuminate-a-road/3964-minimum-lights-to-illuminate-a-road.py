class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for idx, val in enumerate(lights):
            if val > 0:
                diff[max(0, idx - val)] += 1
                diff[min(n, idx + val + 1)] -= 1

        diff[n] += 1

        is_lit = 0
        seg_len = 0
        res = 0
        for d in diff:
            is_lit += d

            if is_lit > 0:
                res += (seg_len + 2) // 3
                seg_len = 0
            else:
                seg_len += 1

        return res
