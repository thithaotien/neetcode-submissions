class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        res = []
        n = len(nums)
        freq = Counter(nums)
        for key, val in freq.items():
            if val > n/3:
                res.append(key)
        return res

        