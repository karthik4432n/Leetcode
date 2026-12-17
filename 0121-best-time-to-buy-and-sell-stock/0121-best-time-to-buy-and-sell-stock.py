class Solution(object):
    def maxProfit(self, prices):
        if len(prices) == 0: return 0
        else:
            p = 0
            m = prices[0]
            for i in range(len(prices)):
                p = max(prices[i] - m, p)
                m = min(m, prices[i])
            return p