class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        a = defaultdict(list)
        for x in strs:
            count = [0] * 26 
            for y in x:
                count[ord(y)- ord("a")] += 1 
            a[tuple(count)].append(x)
        return list(a.values())
            
        