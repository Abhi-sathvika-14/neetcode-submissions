class Solution:
    def isHappy(self, n):
        a = set()

        while n != 1:
            if n in a:
                return False

            a.add(n)
            sum = 0

            while n > 0:
                b = n % 10
                sum = sum + b * b
                n = n // 10

            n = sum

        return True