class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        d = Counter(nums)
        ans = []
        for key, val in d.items():
            if val > n/3:
                ans.append(key)
        return ans

'''
TC: O(n)
SC: O(k)
'''