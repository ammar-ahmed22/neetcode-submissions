class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # expand window to the right while there are no dupes
        # if a dupe is seen, shrink window from left
        # keep track of length on every iteration and update largest seen
        l, largest = 0, 0
        window_set = set()

        for r in range(len(s)):
            while s[r] in window_set:
                window_set.remove(s[l])
                l += 1
            window_set.add(s[r])
            largest = max(largest, r - l + 1)
        
        return largest
