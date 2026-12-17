class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        a nested loop would be O(n^2)
        """
        n = len(nums)

        for i in range(n):
            for j in range(i + 1, n):
                if i == j:
                    continue
                if nums[i] + nums[j] == target:
                    return [i,j]
        