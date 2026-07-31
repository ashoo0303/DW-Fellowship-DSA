class Solution(object):
def predictPartyVictory(self, senate):
"""
:type senate: str
:rtype: str
"""
a = []
b = []

    for i in range(len(senate)):
        if senate[i] == 'R':
            a.append(i)
        else:
            b.append(i)

    while len(a) > 0 and len(b) > 0:

        x = a.pop(0)
        y = b.pop(0)

        if x < y:
            a.append(x + len(senate))
        else:
            b.append(y + len(senate))

    if len(a) > 0:
        return "Radiant"

    return "Dire"