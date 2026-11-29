class Num:
    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, obj, objtype = None):
        if (obj is None):
            return self
        return obj.__dict__.get(self.name, 0)

    def __set__(self, obj, value):
        if (hasattr(value, 'real')):
            obj.__dict__[self.name] = value.real
        elif (hasattr(value, '__len__')):
            obj.__dict__[self.name] = len(value)
        else:
            obj.__dict__[self.name] = value

import sys
exec(sys.stdin.read())
