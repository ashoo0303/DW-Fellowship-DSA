class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        a = set(['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'])

        b = list(s)

        x = 0
        y = len(s) - 1

        while x < y:

            while x < y and b[x] not in a:
                x = x + 1

            while x < y and b[y] not in a:
                y = y - 1

            temp = b[x]
            b[x] = b[y]
            b[y] = temp

            x = x + 1
            y = y - 1

        return "".join(b)