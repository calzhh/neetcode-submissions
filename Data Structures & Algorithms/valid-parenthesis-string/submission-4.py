class Solution:
    def checkValidString(self, s: str) -> bool:
        low = 0 
        high = 0 

        for i in range(len(s)):
            if s[i] == "(":
                low += 1
                high += 1
            if s[i] == ")":
                low -= 1
                high -= 1
            if s[i] == "*":
                low -= 1
                high += 1
            if low < 0:
                low = 0
            if high < 0:
                return False
            print(low, high, s[i])
        return low == 0