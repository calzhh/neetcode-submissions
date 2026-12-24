class Solution:
    def reverse(self, x: int) -> int:
        maxi = 2 ** 31 - 1
        mini = -1 * (2 ** 31 - 1)
        negative = False
        if x < 0:
            negative = True

        x = abs(x)
        temp = int("".join(list(str(x))[::-1]))

        if temp > maxi or temp < mini:
            return 0 
        return temp if not negative else -temp