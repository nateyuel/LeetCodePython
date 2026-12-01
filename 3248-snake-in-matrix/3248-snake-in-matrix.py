class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        r = c = 0

        for comm in commands:
            if comm == "DOWN":
                r += 1
            elif comm == "UP":
                r -= 1
            elif comm == "RIGHT":
                c += 1
            else:
                c -= 1

        return r * n + c