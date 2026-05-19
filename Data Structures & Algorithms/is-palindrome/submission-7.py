class Solution:
    def isPalindrome(self, s: str) -> bool:
        # skip/clean in place with 2 ptrs
        # tc: O(n)
        # sc: O(1)
        l, r = 0, len(s) - 1
        while l < r:
            # move ptr if not alnum
            while l < r and not s[l].isalnum():
                l += 1
            while l < r and not s[r].isalnum():
                r -= 1
            # then compare the lowercase versions
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True
        