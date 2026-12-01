class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [1] * n
        # calculate the product of all left side of an element
        prefix = 1
        for i in range(1, n):
            prefix *= nums[i - 1]
            ans[i] = prefix

        # calculate the product of all element except this element
        suffix = nums[-1]
        for i in range(n - 2, -1, -1):
            ans[i] *= suffix
            suffix *= nums[i]

        return ans
'''
TC:O(N)
SP:O(1)
'''
