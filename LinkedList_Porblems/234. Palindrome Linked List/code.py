class Solution(object):
def isPalindrome(self, head):
"""
:type head: ListNode
:rtype: bool
"""
a = []

    b = head

    while b:
        a.append(b.val)
        b = b.next

    c = 0
    d = len(a) - 1

    while c < d:
        if a[c] != a[d]:
            return False

        c = c + 1
        d = d - 1

    return True