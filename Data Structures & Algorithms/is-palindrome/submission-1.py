class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        

        ns = ''.join([c.lower() if c.isalnum() else '' for c in s])
        left = 0
        right = len(ns) - 1

        while left < right:
            if ns[left] != ns[right]:
                return False
            left += 1
            right -= 1
        return True
        