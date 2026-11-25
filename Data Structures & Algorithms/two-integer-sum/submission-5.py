class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s = []
        for i, val in enumerate(nums):
            if target - val in s:
                return [s.index(target - val), i]
            
            s.append(val)

'''
TC: O(n^2)
SC: O(n)
'''