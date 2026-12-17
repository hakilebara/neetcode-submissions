class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        v   v       v
        2	20	4	10	3	4	5

        result
        3

        ans
        """
        set_nums = set(nums)
        sequence_starters = []
        result = 0
        ans = 0

        for n in nums:
            # is start of sequence (has a left neighbour)
            if n - 1 not in set_nums:
                sequence_starters.append(n)
        
        for s in sequence_starters:
            while s in set_nums:
                result += 1
                s += 1
            ans = max(ans, result)
            result = 0

        return ans



        