class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        pf = ""
        if len(strs) == 1:
            return strs[0]
        for i in range(len(strs[0])):
            for s in strs:
                if len(s) <= i:
                    return pf
                if s[i] != strs[0][i]:
                    return pf
            pf += strs[0][i]
        return pf