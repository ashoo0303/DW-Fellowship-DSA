class Solution(object):
    def validPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """

        def check(a, b):
            while a < b:
                if s[a] != s[b]:
                    return False

                a = a + 1
                b = b - 1

            return True

        x = 0
        y = len(s) - 1

        while x < y:

            if s[x] != s[y]:
                if check(x + 1, y):
                    return True

                if check(x, y - 1):
                    return True

                return False

            x = x + 1
            y = y - 1

        return True