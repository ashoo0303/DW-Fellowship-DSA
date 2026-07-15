from collections import defaultdict

class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        a = defaultdict(list)

        for i in range(len(strs)):
            x = "".join(sorted(strs[i]))

            a[x].append(strs[i])

        b = []

        for i in a:
            b.append(a[i])

        return b