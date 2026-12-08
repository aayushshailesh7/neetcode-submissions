class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vals = set(nums)
        ret = 0 
        for num in vals:
            if (num - 1) not in vals:
                le = 1
                while (num + le) in vals:
                    le += 1 
                ret = max(ret, le)
        return ret 


            
        