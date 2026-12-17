class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        I want to return an array of nums[i], indicies don't matter
        I should be able to sort nums

        condition:
        no duplicate triplets
        the order of values in a triplet doesn't matter

        Can I break this problem down to a 2sum problem?

        If I sort the array I can do a 2sum for every n of nums
        The time Complexity will be O(n^2) though still better
        than a brute force 3 lvl loop of O(n^3)

        How do I handle duplicates?

        -1	0	1	2	-1	-4


            i
            l
                            r
        -4  -1  -1  0   1   2
        
        0   1   2   3   4   5 

        """
        nums.sort()
        result = []

        for i in range(len(nums)):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                if nums[i] + nums[left] + nums[right] == 0:
                    if [nums[i], nums[left], nums[right]] not in result:
                        result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    
                elif nums[i] + nums[left] + nums[right] < 0:
                    left += 1
                else:
                    right -= 1

        return result

                


        