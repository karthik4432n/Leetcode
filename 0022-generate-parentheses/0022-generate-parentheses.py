class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def f(s, o, c):
            if len(s) == 2 * n:
                res.append(s)
                return
            if o < n:
                f(s + '(', o + 1, c)
            if c < o:
                f(s + ')', o, c + 1)

        f('', 0, 0)
        return res