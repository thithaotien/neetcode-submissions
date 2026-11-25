class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        l, r = 0, 1
        maxS = 1
        sl = set()
        sl.add(s[l])
        while r < len(s):
            if r == len(s) - 1:
                if s[r] not in sl:
                    maxS = max(maxS, r - l + 1)
                else:
                    maxS = max(maxS, r - l)
                
            if s[r] not in sl:
                sl.add(s[r])
            else:
                maxS = max(maxS, r - l)
                print(r - l)
                while s[l] != s[r]:
                    sl.remove(s[l])
                    l += 1
                l += 1
            r += 1
        return maxS
                    