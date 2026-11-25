class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        Ts = Counter(s)
        Tt = Counter(t)
        return Ts == Tt

'''
TC: O(n)
SP: (n)
'''