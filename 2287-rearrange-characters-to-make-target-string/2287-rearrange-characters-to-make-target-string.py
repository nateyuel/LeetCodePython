class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        counter = Counter(s)        
        return min(counter[ch] // count for ch, count in Counter(target).items())