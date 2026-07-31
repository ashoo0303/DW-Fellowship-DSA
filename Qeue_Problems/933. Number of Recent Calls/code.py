def __init__(self):
    self.a = []

def ping(self, t):
    self.a.append(t)

    while self.a[0] < t - 3000:
        self.a.pop(0)

    return len(self.a)