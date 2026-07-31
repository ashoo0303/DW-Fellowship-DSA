class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        a = []

        for i in range(len(s)):

            if len(a) > 0 and a[-1] == s[i]:
                a.pop()
            else:
                a.append(s[i])

        return "".join(a)