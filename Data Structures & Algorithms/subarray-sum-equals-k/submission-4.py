class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # calculate prefix array
        prefix = {0 : 1}
        sumcurr = 0
        res = 0
        
        for num in nums:
            sumcurr += num
            diff = sumcurr - k

            res += prefix.get(diff, 0)
            prefix[sumcurr] = 1 + prefix.get(sumcurr, 0)

        return res
        

