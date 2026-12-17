class Solution:
    def isHappy(self, n: int) -> bool:
        s = set()
        while n != 1 and n not in s:
            s.add(n)
            total = 0
            while n > 0:
                t = n % 10
                total += t ** 2
                n //= 10
            n = total
        return n == 1