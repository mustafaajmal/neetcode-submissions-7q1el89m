class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = prices[0]

        max_prof = 0

        for price in prices[1:]:
            right = price
            if right - left > max_prof:
                max_prof = right - left
            elif right - left < 0:
                left = price

        return max_prof