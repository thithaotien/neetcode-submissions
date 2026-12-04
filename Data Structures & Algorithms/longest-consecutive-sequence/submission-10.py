class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        # convert list to set for O(1) lookups
        arr = set(nums)
        ans = 1
        for num in arr:
            if num - 1 not in arr:
                cnt = 1
                while num + cnt in arr:
                    cnt += 1
                ans = max(ans, cnt)

        return ans
'''
TC: O(n)
SP: O(n)
'''