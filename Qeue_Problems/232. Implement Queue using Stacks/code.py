class MyQueue(object):

    def __init__(self):
        self.a = []
        self.b = []

    def push(self, x):
        self.a.append(x)

    def pop(self):
        if len(self.b) == 0:
            while len(self.a) > 0:
                x = self.a.pop()
                self.b.append(x)

        return self.b.pop()

    def peek(self):
        if len(self.b) == 0:
            while len(self.a) > 0:
                x = self.a.pop()
                self.b.append(x)

        return self.b[-1]

    def empty(self):
        if len(self.a) == 0 and len(self.b) == 0:
            return True

        return False