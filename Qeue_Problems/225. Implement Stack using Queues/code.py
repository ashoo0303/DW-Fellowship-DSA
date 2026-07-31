def __init__(self):
    self.a = []
    self.b = []

def push(self, x):
    self.b.append(x)

    while len(self.a) > 0:
        y = self.a.pop(0)
        self.b.append(y)

    temp = self.a
    self.a = self.b
    self.b = temp

def pop(self):
    return self.a.pop(0)

def top(self):
    return self.a[0]

def empty(self):
    if len(self.a) == 0:
        return True

    return False