def objcount(cls):
    cls.counter = 0

    prev_init = cls.__init__
    def __init__(self, *args, **kwargs):
        cls.counter += 1
        return prev_init(self, *args, **kwargs)
    cls.__init__ = __init__

    prev_del = getattr(cls, '__del__', None)
    def __del__(self):
        cls.counter -= 1
        if (prev_del is not None):
            prev_del(self)
    cls.__del__ = __del__

    return cls

import sys
exec(sys.stdin.read())
