class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isAlphanumeric(char: str) -> bool:
            if len(char) != 1:
                raise ValueError("must be a single character")
            try:
                num = int(char)
                print('heh')
                return True
            except:
                code = ord(char.lower())
                if code >= ord('a') and code <= ord('z'):
                    return True
                return False
    
        l, r = 0, len(s) - 1
        while l < r:
            while l < r and not isAlphanumeric(s[l]):
                l += 1
            while l < r and not isAlphanumeric(s[r]):
                r -= 1
            
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        
        return True