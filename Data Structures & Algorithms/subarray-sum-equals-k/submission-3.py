class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        curSum = 0
        pf = {0:1}
        for num in nums:
            curSum += num
            diff = curSum - k
            res += pf.get(diff, 0)
            pf[curSum] = 1 + pf.get(curSum, 0)
        return res
          