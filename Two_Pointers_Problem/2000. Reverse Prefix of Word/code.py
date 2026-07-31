class Solution(object):
    def reversePrefix(self, word, ch):
        """
        :type word: str
        :type ch: str
        :rtype: str
        """
        a = -1

        for i in range(len(word)):
            if word[i] == ch:
                a = i
                break

        if a == -1:
            return word

        b = word[:a + 1]
        b = b[::-1]

        return b + word[a + 1:]