class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        price
                b
                            s
        10	1	5	6	7	1

        day
        0   1   2   3   4   5

        profit
        6

        result
        6

        I think I can take a greedy approach here but how?
        I want to buy at the lowest and sell at the highest

        what would be a brute force approach?
            to try every combination for every prices[i] -> TC O(n^2)
            len(prices) <= 100 so a brute force could work

        """
        result = 0
        for buy in range(len(prices) - 1):
            sell = buy + 1
            while sell < len(prices):
                profit = prices[sell] - prices[buy]
                if profit > 0:
                    result = max(result, profit)
                sell += 1


        return result