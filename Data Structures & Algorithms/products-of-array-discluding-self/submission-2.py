class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        idx
            0   1   2   3
        nums
            1   2   4   6

        prefix[i] = prefix[i-1] * nums[i-1]
            1   1   2   8

        postfix[i] = postfix[]

            48  24  6   1
        """
        n = len(nums)
        prefix = [1] * n
        postfix = [1] * n
        output = [1] * n

        # populate prefix
        for i in range(1, n):
            prefix[i] = prefix[i-1] * nums[i-1]
        
        # populate postfix
        for i in range(n - 2, -1, -1):
            postfix[i] = postfix[i+1] * nums[i+1]

        for i in range(n):
            output[i] = prefix[i] * postfix[i]
        return output
        
        