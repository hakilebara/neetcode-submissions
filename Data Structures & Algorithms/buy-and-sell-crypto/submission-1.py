class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        I could do a brute force TC O(n^2)
        but there is a greedy solution I'd liek to try

        prices
                            v
        10	1	5	6	7	1

        days
        0   1   2   3   4   5

        min_price
    inf 10  1   1   1   1   1

        profit
        0   0   4   5   6   0

        max_profit

        for each element of the array compare today's price with a current minimum
        (starts at float("inf"))
        then do today_price - minimum and return the max value found
        """
        min_price = float("inf")
        result = 0
        for p in prices:
            min_price = min(min_price, p)
            profit = p - min_price
            if profit > 0:
                result = max(result, profit)
        return result