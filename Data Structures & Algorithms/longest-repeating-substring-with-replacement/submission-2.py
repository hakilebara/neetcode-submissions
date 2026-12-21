from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left, best = 0, 0
        dic = defaultdict(int)
        
        for right in range(len(s)):
            dic[s[right]] += 1

            while (right - left + 1) - max(dic.values()) > k:
                dic[s[left]] -= 1
                left += 1

            best = max(best, right - left + 1)
        return best