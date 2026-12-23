class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        cities = {citya: cityb for (citya, cityb) in paths}

        for (citya, cityb) in paths:
            if not cities.get(cityb):
                return cityb