
"""class Center:
    def __set_name__(self, owner, name):
        seld.name = name

    def __get__(self, obj, objtype=None):
        return obj.__dict__[self.name]
        
    def __set__(self, obj, val=(0,0)):
        m, n = val
        for a, b in obj.__dict__[self.name]:
            m += a; n += b
        obj.__dict__[self.name] = (m, n)"""


class Square:
    __match_args__ = "x", "y", "w"
    def __init__(self, x, y, w):
        self.x = x
        self.y = y
        self.w = w

    @property
    def h(self):
        return self.w

    @property
    def s(self):
        return self.w * self.w

    @h.setter
    def h(self, val):
        self.w = val
        self.s = val * val      

    @s.setter
    def s(self, val): pass

    @property
    def center(self):
        return (self.x + self.w/2, self.y + self.w/2)

    @center.setter
    def center(self, val):
        if len(val) == 4:
            x1, y1, x2, y2 = val
            self.x = x1 + x2 - self.w/2
            self.y = y1 + y2 - self.w/2
        else:
            self.x = x1 - self.w/2
            self.y = y1 - self.w/2
        

import sys
exec(sys.stdin.read())
