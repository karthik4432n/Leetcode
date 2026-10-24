class Solution:
    def generateTheString(self, n: int) -> str:
        return 'a' * (n if n % 2 else n - 1) + ('b' if n % 2 == 0 else '')