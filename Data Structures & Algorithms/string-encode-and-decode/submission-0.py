class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            s_len = len(s)
            res += str(s_len) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        i = 0
        res = []

        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1 
            
            length = int(s[i:j])
            word = s[j + 1: j + length + 1 ]

            res.append(word)

            i = j + length + 1

        return res