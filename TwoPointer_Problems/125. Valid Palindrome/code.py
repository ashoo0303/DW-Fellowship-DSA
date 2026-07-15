class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        a = 0
        b = len(s) - 1

        while a < b:

            if not s[a].isalnum():
                a = a + 1

            elif not s[b].isalnum():
                b = b - 1

            else:
                if s[a].lower() != s[b].lower():
                    return False

                a = a + 1
                b = b - 1

        return True
        