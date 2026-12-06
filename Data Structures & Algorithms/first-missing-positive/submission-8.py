class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums.sort()
        if nums[-1] <= 0:
            return 1
        if len(nums) == 1:
            return 1 if nums[0] != 1 else 2
        for i in range(len(nums)):
            if nums[i] <= 0:
                continue
            
            if nums[i] > 1 and (i == 0 or nums[i - 1] <= 0):
                return 1
            if i < len(nums) - 1:
                if nums[i + 1] > nums[i] + 1:
                    return nums[i] + 1
            else:
                return nums[-1] + 1


'''
TC :O(nlogn)
SC: O(1)
'''
        
