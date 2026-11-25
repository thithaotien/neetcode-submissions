class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ans = ""
        length = float("inf")
        shortest_word = ""

        # find shortest word
        for w in strs:
            if len(w) < length:
                length = len(w)
                shortest_word = w

        if length == 0:
            return ""

        for i in range(length):
            for w in strs:
                if w[i] != shortest_word[i]:
                    return ans

            ans += shortest_word[i]

        return ans
        
'''
TC: O(n*m)
SP: O(1)
'''        