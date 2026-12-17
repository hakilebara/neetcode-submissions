class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash = collections.defaultdict(list)
        for s in strs:
            key = tuple((sorted(s)))
            hash[key].append(s)

        return list(hash.values())
        