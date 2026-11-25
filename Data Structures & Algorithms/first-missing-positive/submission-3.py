class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        new_nums = set(nums)
        for i in range(1, len(new_nums) + 2):
            if i not in new_nums:
                return i