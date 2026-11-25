import heapq
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        tmp = [0] * 100001
        res = []
        for num in nums:
            tmp[50000 + num] += 1
        for i in range(len(tmp)):
            while tmp[i] != 0:
                res.append(i - 50000)
                tmp[i] -= 1
        return res
                