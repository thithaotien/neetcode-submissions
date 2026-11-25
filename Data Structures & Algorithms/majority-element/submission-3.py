class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        ans, count = 0, 0

        for num in nums:
            if count == 0:
                ans = num
                count = 1
            else:
                count += (1 if ans == num else -1)

        return ans

'''
TC: O(n)
SC: O(1)
'''