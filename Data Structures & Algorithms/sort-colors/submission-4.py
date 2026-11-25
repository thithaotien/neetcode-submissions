class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k, h = 0, n - 1
        
        for i in range(n):
            if nums[i] == 0:
                nums[i], nums[k] = nums[k], nums[i]
                k += 1
        for i in range(n - 1, -1, -1):
            if nums[i] == 2:
                nums[i], nums[h] = nums[h], nums[i]
                h -= 1

'''
TC: O(n)
SC: O(1)
'''