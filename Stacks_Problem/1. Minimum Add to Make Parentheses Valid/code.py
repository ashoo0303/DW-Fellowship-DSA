class Solution(object):
def minAddToMakeValid(self, s):
"""
:type s: str
:rtype: int
"""
a = 0
b = 0

    for i in range(len(s)):

        if s[i] == '(':
            a = a + 1

        else:
            if a > 0:
                a = a - 1
            else:
                b = b + 1

    return a + b