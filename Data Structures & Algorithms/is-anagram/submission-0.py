class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        def ch2num(c: str) -> int:
            return ord(c) - ord('a')
        if len(s) != len(t):
            return False
        freq = [0] * 26
        n = len(s)
        for i in range(n):
            freq[ch2num(s[i])] += 1
            freq[ch2num(t[i])] -= 1
        
        return all([True if num == 0 else False for num in freq])
        