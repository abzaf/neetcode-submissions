class Solution:
    def isPalindrome(self, s: str) -> bool:
        st = "".join(c.lower() for c in s if c.isalnum())
        k = len(st)

        if st[:k] == st[0:k][::-1]:
            return True
        else:
            return False