class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        vals = {}
        for num in nums:
            if num in vals:
                vals[num] += 1
            else:
                vals[num] = 1
        bucket = []
        for i in range(len(nums) + 1):
            bucket.append([])
        for num, count in vals.items():
            bucket[count].append(num)
        res = []
        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                res.append(num)
            if(len(res) == k):
                return res

        
        

 

        