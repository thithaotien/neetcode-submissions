class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # calculate prefix array
        prefix = defaultdict(int)
        prefix[0] = 1
        sumcurr = 0
        res = 0
        
        for num in nums:
            sumcurr += num
            diff = sumcurr - k

            if diff in prefix:
                res += prefix[diff]
            
            prefix[sumcurr] +=1
        return res
        

'''
TC: O(n)
SC: O(n)
'''