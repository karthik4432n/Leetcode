class Solution:
    def fib(self, n: int) -> int:
        f,s =0,1
        for _ in range(1,n+1):
            t=f+s
            f=s
            s=t
        return f