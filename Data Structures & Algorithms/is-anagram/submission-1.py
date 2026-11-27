class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        def char2num(c: str) -> int:
            return ord(c) - ord('a')
        freq = [0] * 26
        n = len(s)
        for i in range(n):
            freq[char2num(s[i])] += 1
            freq[char2num(t[i])] -= 1
        
        return all([True if num == 0 else False for num in freq])

