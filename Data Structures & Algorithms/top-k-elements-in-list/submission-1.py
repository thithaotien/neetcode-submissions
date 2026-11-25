from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        res = []
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        for key, val in freq.items():
            if len(res) < k:
                res.append([key, val])
                res.sort(key=lambda x:x[1], reverse=True)
                continue
            if val > res[k-1][1]:
                res.pop()
                res.append([key, val])
                res.sort(key=lambda x:x[1], reverse=True)
        return [key for key, val in res]

            

        