class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = curSum = 0
        pfSum = {0:1}
        for num in nums:
            curSum += num
            diff = curSum - k
            res += pfSum.get(diff, 0)
            pfSum[curSum] = 1 + pfSum.get(curSum, 0)
        return res
          