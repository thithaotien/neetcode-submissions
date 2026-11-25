class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s = {}

        for i, val in enumerate(nums):
            if target - val in s:
                return [s[target - val], i]
            
            s[val] = i

'''
TC: O(n)
SC: O(n)
'''