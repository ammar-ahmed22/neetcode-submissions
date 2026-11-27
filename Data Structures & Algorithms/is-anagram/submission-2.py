class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        n = len(s)
        freq = [0] * 26 # frequency map (26 lowercase english chars)
        def char2num(char: str) -> int:
            if len(char) != 1:
                raise ValueError("must be a single character")
            return ord(char) - ord('a')
        
        for i in range(n):
            freq[char2num(s[i])] += 1
            freq[char2num(t[i])] -= 1
        
        return all([True if num == 0 else False for num in freq])
        
