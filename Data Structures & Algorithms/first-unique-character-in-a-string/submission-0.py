class Solution:
    def firstUniqChar(self, s: str) -> int:
        seen = {}
        for x in s:
            seen[x] = seen.get(x, 0) + 1 

        for i, y in enumerate(s):
            if seen[y] == 1:
                return i
        return -1