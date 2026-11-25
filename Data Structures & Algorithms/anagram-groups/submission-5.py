from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        for s in strs:
            l = sorted(s)
            arranged_s = "".join(l)
            if arranged_s not in d:
                d[arranged_s] = [s]
                continue
            d[arranged_s].append(s)
        return list(d.values())