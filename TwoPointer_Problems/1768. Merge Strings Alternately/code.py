class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        a = ""
        i = 0

        while i < len(word1) and i < len(word2):
            a = a + word1[i]
            a = a + word2[i]
            i = i + 1

        while i < len(word1):
            a = a + word1[i]
            i = i + 1

        while i < len(word2):
            a = a + word2[i]
            i = i + 1

        return a