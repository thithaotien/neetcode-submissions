class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums.sort()
        if nums[0] > 1:
            return 1
        for i in range(1, len(nums)):
            if nums[i] <= 0:
                continue
            if nums[i] > 1 and nums[i - 1] <= 0:
                return 1
            if nums[i] == 1:
                continue
            if nums[i] - nums[i - 1] == 1 or nums[i] - nums[i - 1] == 0:
                continue
            else:
                return nums[i - 1] + 1
        return nums[len(nums)-1] + 1 if nums[len(nums)-1] > 0 else 1


