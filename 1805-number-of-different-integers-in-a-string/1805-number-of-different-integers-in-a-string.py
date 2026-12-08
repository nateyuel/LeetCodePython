class Solution:
    def numDifferentIntegers(self, word: str) -> int:
        result = set()
        temp = ""

        for ch in word:
            if ch.isnumeric(): 
                temp += ch 
            else:
                if temp:
                    result.add(int(temp))

                temp = ""

        if temp:
            result.add(int(temp))

        return len(result) 