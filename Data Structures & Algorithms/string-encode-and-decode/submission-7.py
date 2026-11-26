class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s))
            encoded += "#"
            encoded += s

        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        l, r = 0, 0
        while r < len(s):
            if s[r] == "#":
                length = int(s[l:r])
                l = r + length + 1
                decoded.append(s[r + 1:l])
                r = l
            r += 1
        return decoded

        

        