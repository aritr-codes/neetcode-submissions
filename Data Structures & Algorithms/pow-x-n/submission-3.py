class Solution:
    def myPow(self, x: float, n: int) -> float:
        res = 1
        is_negative = n < 0
        n = abs(n)

        while n != 0:
            if n % 2 != 0:
                res *= x
            x *= x
            n //= 2

        if is_negative:
            return 1/res
        else:
            return res