class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = Counter(nums)
        l = []
        d_sorted = dict(sorted(d.items(), key=lambda item:item[1], reverse=True))
        for key in d_sorted:
            if k > 0:
                l.append(key)
                k -= 1
        return l


