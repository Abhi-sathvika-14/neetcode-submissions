class Solution:
    def reverseBits(self, n):
        a = 0

        for i in range(32):
            b = n % 2
            a = a * 2 + b
            n = n // 2

        return a