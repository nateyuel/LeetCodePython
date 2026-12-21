class Solution:
    def vowelStrings(self, words: list[str], left: int, right: int) -> int:
        vowels = ['a', 'e', 'i', 'o', 'u']
        result = 0

        for idx in range(left, right + 1):
            word = words[idx]
            if word[0] in vowels and word[-1] in vowels:
                result += 1

        return result
        