class Solution:
    def bitcount(self, n: int) -> int:
        count = 0
        i = 1
        while n >= i:
            if n & i != 0:
                count += 1
            i <<= 1
        return count

    def countBits(self, n: int) -> List[int]:
        result = []
        for v in range(n+1):
            result.append(self.bitcount(v))
        return result
        