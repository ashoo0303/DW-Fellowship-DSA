from collections import Counter

class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        a = Counter(arr)

        b = a.values()

        if len(b) == len(set(b)):
            return True

        return False