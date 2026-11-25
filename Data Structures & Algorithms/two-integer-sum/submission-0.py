class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l = []
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in l:
                return [l.index(complement), i]
            else:
                l.append(nums[i])