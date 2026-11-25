class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        hold, no_hold = 0, 0
        for i in range(n - 1, -1, -1):
            temp = no_hold
            no_hold = max(no_hold, -prices[i] + hold)
            hold = max(hold, prices[i] + temp)

        return no_hold

