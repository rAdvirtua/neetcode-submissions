class Solution:
    def isPalindrome(self, s: str) -> bool:
        a = ""
        for x in s:
            if x in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789":
                a += x
        a = a.lower()
        return a==a[::-1]