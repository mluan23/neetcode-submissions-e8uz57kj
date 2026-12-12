class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += (str(len(s)))
            res += "|"
            res += s
        return res
    def decode(self, s: str) -> List[str]:
        res = []
        ptr = 0
        n  = len(s)
        while ptr < n:
            length = ""
            while s[ptr] != "|":
                length += s[ptr]
                ptr += 1
            ptr += 1
            length = int(length)
            res.append(s[ptr:ptr+length])
            ptr+=length
        return res 