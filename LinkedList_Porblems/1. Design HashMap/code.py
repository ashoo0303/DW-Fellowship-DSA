def __init__(self):
    self.arr = [-1] * 1000001

def put(self, key, value):
    """
    :type key: int
    :type value: int
    :rtype: None
    """
    self.arr[key] = value

def get(self, key):
    """
    :type key: int
    :rtype: int
    """
    return self.arr[key]

def remove(self, key):
    """
    :type key: int
    :rtype: None
    """
    self.arr[key] = -1