class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        prefix = 1
        suffix = 1
        res.append(prefix)
        for i in range(len(nums) - 1):
            prefix *= nums[i]
            res.append(prefix)
        
        for i in range(len(nums)-1, 0, -1):
            suffix *= nums[i]
            res[i-1] *= suffix
        return res