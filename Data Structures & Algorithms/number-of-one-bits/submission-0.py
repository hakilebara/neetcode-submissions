class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        i = 1
        while n >= i:
            if n & i != 0:
                count += 1
            i <<= 1
        return count
        