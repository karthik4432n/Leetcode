class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def f(x):
            a = []
            for c in x:
                if c == '#':
                    if a:
                        a.pop()
                else:
                    a.append(c)
            return a

        return f(s) == f(t)