class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        vals = {}
        if (len(s) != len(t)):
            return False 
        for x in s:
            vals[x] = vals.get(x, 0) + 1
        for y in t:
            if y in vals:
                vals[y] -= 1
            else:
                return False 
            if vals[y] < 0:
                return False
        return True