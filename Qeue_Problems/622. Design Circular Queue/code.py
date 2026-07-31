
def __init__(self, k):
    self.a = [0] * k
    self.b = k
    self.c = 0
    self.d = 0
    self.e = 0

def enQueue(self, value):
    if self.e == self.b:
        return False

    self.a[self.d] = value
    self.d = (self.d + 1) % self.b
    self.e = self.e + 1

    return True

def deQueue(self):
    if self.e == 0:
        return False

    self.c = (self.c + 1) % self.b
    self.e = self.e - 1

    return True

def Front(self):
    if self.e == 0:
        return -1

    return self.a[self.c]

def Rear(self):
    if self.e == 0:
        return -1

    x = (self.d - 1) % self.b
    return self.a[x]

def isEmpty(self):
    if self.e == 0:
        return True

    return False

def isFull(self):
    if self.e == self.b:
        return True

    return False