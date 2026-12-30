class Solution:
    def isPalindrome(self, s: str) -> bool:
        end = len(s) -1
        for i in range(len(s)):
            if not s[i].isalnum():
                continue
            while not s[end].isalnum():
                end-=1
            if s[i].lower() != s[end].lower():
                return False
            else:
                end-=1
        return True
        
        