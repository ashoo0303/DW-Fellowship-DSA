def __init__(self, homepage):
    """
    :type homepage: str
    """
    self.a = [homepage]
    self.b = 0

def visit(self, url):
    """
    :type url: str
    :rtype: None
    """
    self.a = self.a[:self.b + 1]
    self.a.append(url)
    self.b += 1

def back(self, steps):
    """
    :type steps: int
    :rtype: str
    """
    self.b = max(0, self.b - steps)
    return self.a[self.b]

def forward(self, steps):
    """
    :type steps: int
    :rtype: str
    """
    self.b = min(len(self.a) - 1, self.b + steps)
    return self.a[self.b]