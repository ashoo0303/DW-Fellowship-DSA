class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        a = []

        for i in range(len(s)):

            if s[i] == '(' or s[i] == '[' or s[i] == '{':
                a.append(s[i])

            else:
                if len(a) == 0:
                    return False

                x = a.pop()

                if s[i] == ')' and x != '(':
                    return False

                if s[i] == ']' and x != '[':
                    return False

                if s[i] == '}' and x != '{':
                    return False

        if len(a) == 0:
            return True

        return False