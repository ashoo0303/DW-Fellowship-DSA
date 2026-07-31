class MinStack(object):

    def __init__(self):
        self.a = []
        self.b = []

    def push(self, val):
        self.a.append(val)

        if len(self.b) == 0:
            self.b.append(val)
        else:
            if val < self.b[-1]:
                self.b.append(val)
            else:
                self.b.append(self.b[-1])

    def pop(self):
        self.a.pop()
        self.b.pop()

    def top(self):
        return self.a[-1]

    def getMin(self):
        return self.b[-1]