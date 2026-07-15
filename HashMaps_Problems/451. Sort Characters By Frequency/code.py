from collections import Counter

class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        a = Counter(s)

        b = a.most_common()

        c = ""

        for i in range(len(b)):
            c = c + (b[i][0] * b[i][1])

        return c