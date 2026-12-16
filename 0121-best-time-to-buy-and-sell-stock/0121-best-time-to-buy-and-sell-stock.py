class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l = h = prices[0]
        max1 = 0
        for price in prices :
            if price < l:
                l = h = price
            elif price > h :
                h = price
                max1 = max(max1 , h - l)
        return max1
