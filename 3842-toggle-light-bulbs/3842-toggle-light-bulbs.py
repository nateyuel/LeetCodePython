class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        counter = Counter(bulbs)
        result = []

        for bulb, freq in counter.items():
            if freq % 2 == 1:
                result.append(bulb)
            
        result.sort()
        return result
            