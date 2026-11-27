class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isAlphanumeric(char: str) -> bool:
            if len(char) != 1:
                raise ValueError("must be a single character")
            try:
                num = int(char)
                return True
            except:
                code = ord(char.lower())
                if code >= ord('a') and code <= ord('z'):
                    return True
                return False
        def normalize(char: str) -> str:
            if len(char) != 1:
                raise ValueError("must be a single character")
            return char.lower()

        l, r = 0, len(s) - 1
        while l <= r:
            if not isAlphanumeric(s[l]):
                l += 1
                continue
            if not isAlphanumeric(s[r]):
                r -= 1
                continue
            if normalize(s[l]) != normalize(s[r]):
                return False
            l += 1
            r -= 1
        return True
            
        