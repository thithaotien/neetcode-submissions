class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 0:
            return [[""]]
        anagram_dict = defaultdict()
        for s in strs:
            anagram_list = [0] * 26
            for c in s:
                anagram_list[ord(c) - ord('a')] += 1
            anagram_tuple = tuple(anagram_list)
            if anagram_tuple in anagram_dict:
                anagram_dict[anagram_tuple].append(s)
            else:
                anagram_dict[anagram_tuple] = [s]
        
        return list(anagram_dict.values())