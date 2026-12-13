class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i, val in enumerate(nums):
            if val > 0:
                break
            if i > 0 and val == nums[i - 1]:
                continue
            left = i + 1 
            right = len(nums) - 1
            while left < right:
                tsum = val + nums[left] + nums[right]
                if tsum == 0:
                    res.append([val, nums[left], nums[right]])
                    left += 1 
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                elif tsum > 0:
                    right -= 1
                else:
                    left += 1
        return res

            
         