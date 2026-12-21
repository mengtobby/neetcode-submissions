class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        l = 0
        r = len(s) - 1

        def ispal(l,r):

            while l < r:
                if s[l] == s[r]:

                    l += 1
                    r-=1
                else:
                    return False
            
            return True

        while l < r:

            if s[r] != s[l]:
                return ispal(l+1,r) or ispal(l,r-1)

            l += 1
            r -=1    

        return True