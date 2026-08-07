class Solution(object):
def mergeTwoLists(self, list1, list2):
"""
:type list1: Optional[ListNode]
:type list2: Optional[ListNode]
:rtype: Optional[ListNode]
"""
a = ListNode(0)
b = a

    while list1 and list2:

        if list1.val <= list2.val:
            b.next = list1
            list1 = list1.next
        else:
            b.next = list2
            list2 = list2.next

        b = b.next

    if list1:
        b.next = list1
    else:
        b.next = list2

    return a.next