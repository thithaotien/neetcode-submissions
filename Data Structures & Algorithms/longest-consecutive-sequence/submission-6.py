class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        arr = set(nums)
        new_arr = list(arr)
        new_arr.sort()
        ans = 1
        cnt = 1
        n = len(new_arr)
        k = 0
        while k < n - 1:
            if new_arr[k + 1] == new_arr[k] + 1:
                cnt += 1
                
            else:
                ans = max(ans, cnt)
                cnt = 1
            k += 1 
        ans = max(ans, cnt)  
        return ans
'''
TC: O(n)
SP: O(n)
'''