class Solution(object):
def makeGood(self, s):
"""
:type s: str
:rtype: str
"""
a = [];

    for i in range(len(s)):

        if len(a) > 0:
            if a[-1].lower() == s[i].lower() and a[-1] != s[i]:
                a.pop()
            else:
                a.append(s[i])
        else:
            a.append(s[i])

    return "".join(a)