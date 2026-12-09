class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        new_s = "".join(char for char in s if char.isalnum()).lower()

        l, r = 0, len(new_s) - 1

        while l <= r:

            if new_s[l] == new_s[r]:
                l += 1
                r -= 1
            else:
                return False
        
        return True