class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = []
        for num in nums:
            if s and num in s:
                return True
            
            s.append(num)

        return False

'''
TC: O(n)
SP: O(n)
'''