class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        result = 0
        idx = 0 
        if ruleKey == "color":
            idx = 1
        elif ruleKey == "name":
            idx = 2 

        for item in items:
            if ruleValue == item[idx]:
                result += 1
        
        return result 