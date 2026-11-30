class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        m = len(num1)
        n = len(num2)
        res = [0] * (m + n)

        if num1 == '0' or num2 == '0':
            return '0'

        for i in range(m-1, -1, -1):
            for j in range(n-1, -1, -1):
                mul = int(num1[i]) * int(num2[j])
                pos = i + j + 1

                total = mul + res[pos]

                res[pos] = total % 10
                res[pos - 1] += total // 10
        return ("".join(map(str, res)).lstrip('0')) 
                