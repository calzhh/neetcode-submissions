class Solution:
    def romanToInt(self, s: str) -> int:
        convert = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

        weirds = {"IV": 4, "IX": 9, "XL": 40, "XC": 90, "CD": 400, "CM": 900}
        res = 0
        used = False
        for i in range(len(s)):
            if used:
                used = False
                continue

            fake_str = ""
            j = i + 1 
            if (s[i] == "I" or s[i] == "X" or s[i] == "C") and j < len(s):
                fake_str += s[i]
                fake_str += s[j]
                print(fake_str)
                if fake_str in weirds:
                    res += weirds[fake_str]
                    used = True
                else:
                    res += convert[s[i]]
            else:
                res += convert[s[i]]
            print(res)
        return res