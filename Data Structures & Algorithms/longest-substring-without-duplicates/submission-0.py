class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        I am going to use a sliding window algorithm
        with two pointers left and right
        the shrinking window condition will be that
        curr in seen

            0   1   2   3   4   5   6
                l
                            r
            z   x   y   z   x   y   z

            seen = {x, y, z}
            ans  =  3

        """
        left = ans = 0
        seen = set()
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            ans = max(ans, right - left + 1)
        return ans

        