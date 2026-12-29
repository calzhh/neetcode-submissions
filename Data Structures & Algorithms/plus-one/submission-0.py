class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        number = ""
        for index, digit in enumerate(digits):
            number += str(digit)

        number = int(number)
        number += 1
        number = str(number)
        res = []

        for i in range(len(number)):
            res.append(int(number[i]))

        return res