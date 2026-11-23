

class Dsc:

    def __get__(self, obj, cls):
        print(f"Get from {cls}:{repr(obj)}")
        return obj._value

    def __set__(self, obj, val):
        print(f"Set in {repr(obj)} to {val}")
        obj._value = val

    def __delete__(self, obj):
        print(f"Delete from {repr(obj)}")
        obj._value = None

class C:
        data = Dsc()

        def __init__(self, name):
            self.data = name

        def __str__(self):
            return f"<{self.data}>"

class Counter:
    _cnt = 0

    def __set__(self, obj, val = 1):
          obj._cnt = val
    def __delete__(self, obj):
         obj._cnt -= 1
    def __get__(self, obj):
         return obj._cnt

class C:
    counter = Counter()
    def __init__(self):
        self.counter += 1
    def __del__(self):
        self.counter -= 1




class A:

    def __init__(self, val):
        self._val = val
    
    @property
    def age(self):
         return self._val
    
    @age.setter
    def age(self, val):
         if (val <= 128): self._val = val
         else: print("too old!")

    @age.deleter
    def age(self):
         del self._val
