class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        f = [0] * 2001
        h = []
        heapq.heapify_max(h)
        ans = []
        for num in nums:
            f[num + 1000] += 1

        for i, count in enumerate(f):
            heapq.heappush_max(h, (count, i))

        while k:
            count, i = heapq.heappop_max(h)
            ans.append(i - 1000)
            k -= 1

        return ans

'''
TC: O(k * logn + n)
SC: O(number of instinct element)
'''