class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        vals = defaultdict(int)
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
        ret = []
        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                ret.append(num)
            if (len(ret) == k):
                return ret 
        


