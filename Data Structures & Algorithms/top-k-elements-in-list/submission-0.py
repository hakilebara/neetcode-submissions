from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        I want to return the k most frequent elements with the array nums.
        What can I do? 

        [X] I am thinking of a sliding window algorithm
        A sliding window would give me the largest consecutive subarray
        of identical values.

        [ ] I could use a hash table and loop through nums
        with a defaultdict(int) I should be able to get :

            dict {
                1: 1,
                2: 2,
                3: 3,
            }
        
        Challenge: sorting a hashmap's keys by value
        I can naively append all the k,v of the hashm into the return array ans
        then sort ans and finally return the k first items of ans


        """
        res = []
        ans = []
        dict = defaultdict(int)
        for n in nums:
            dict[n] += 1

        for key, val in dict.items():
            res.append((val, key))

        res.sort(reverse=True)
        for i in range(k):
            _, k = res[i]
            ans.append(k)

        return ans


        