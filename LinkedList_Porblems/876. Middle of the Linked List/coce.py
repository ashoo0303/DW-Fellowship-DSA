class Solution:
    def middleNode(self, head):
        a = head
        b = head

        while b and b.next:
            a = a.next
            b = b.next.next

        return a