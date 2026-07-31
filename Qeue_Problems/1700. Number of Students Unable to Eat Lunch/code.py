class Solution(object):
def countStudents(self, students, sandwiches):
"""
:type students: List[int]
:type sandwiches: List[int]
:rtype: int
"""
a = 0
b = 0

    for i in range(len(students)):
        if students[i] == 0:
            a = a + 1
        else:
            b = b + 1

    for i in range(len(sandwiches)):
        if sandwiches[i] == 0:
            if a > 0:
                a = a - 1
            else:
                break
        else:
            if b > 0:
                b = b - 1
            else:
                break

    return a + b