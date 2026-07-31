class Solution(object):
def findTheWinner(self, n, k):
"""
:type n: int
:type k: int
:rtype: int
"""
a = []

    for i in range(1, n + 1):
        a.append(i)

    b = 0

    while len(a) > 1:
        b = (b + k - 1) % len(a)
        a.pop(b)

    return a[0]