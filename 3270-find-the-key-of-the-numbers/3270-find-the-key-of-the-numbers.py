class Solution:
    def generateKey(self, num1: int, num2: int, num3: int) -> int:
        a, b, c = f"{num1:04}", f"{num2:04}", f"{num3:04}"
        return int("".join(str(min(int(a[i]), int(b[i]), int(c[i]))) for i in range(4)))
