class Solution(object):
def minRemoveToMakeValid(self, s):
"""
:type s: str
:rtype: str
"""
a = []
b = []

    for i in range(len(s)):

        if s[i] == '(':
            a.append(i)

        elif s[i] == ')':
            if len(a) > 0:
                a.pop()
            else:
                b.append(i)

    for i in a:
        b.append(i)

    c = ""

    for i in range(len(s)):
        if i not in b:
            c = c + s[i]

    return c