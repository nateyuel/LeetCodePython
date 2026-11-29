class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        result = []
        exist = set()

        for ch in words[0]:
            if ch in exist:
                continue 

            common_count = float("inf")
            for word in words:
                common_count = min(common_count, word.count(ch))
            
            for _ in range(common_count):
                result.append(ch)
            exist.add(ch)
        
        return result 
        

