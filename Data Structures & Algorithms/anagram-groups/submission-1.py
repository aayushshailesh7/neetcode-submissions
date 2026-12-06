class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        vals = defaultdict(list)
        for x in strs:
            count = [0] * 26 
            for s in x:
                count[ord(s) - ord("a")] += 1
            vals[tuple(count)].append(x)
        return list(vals.values())
        