class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        def f(s):
            h, m, sec = map(int, s.split(':'))
            return h*3600 + m*60 + sec
        return f(endTime) - f(startTime)