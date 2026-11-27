class Solution:

    def encode(self, strs: List[str]) -> str:
        # length of string + delimiter + string
        # during decode, we parse number until delimiter and then grab the characters after delimiter 
        # given length for the string
        encoded = ""
        for s in strs:
            length = len(s)
            encoded += str(length) + "#" + s
        return encoded


    def decode(self, s: str) -> List[str]:
        print(s)
        decoded = []
        i = 0
        while i < len(s):
            length_str = ""
            while i < len(s) and s[i] != "#":
                length_str += s[i]
                i += 1
            if length_str == '':
                break
            start = i + 1 # skip delimiter
            end = start + int(length_str)
            decoded.append(s[start:end])
            i = end
        return decoded