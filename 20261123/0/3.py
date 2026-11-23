class C:
    __slots__ = "a", "b"
    ro = 67

from string import ascii_letters
class Trad:
    def __init__(self):
        for attr in ascii_letters:
            setattr(self, attr, attr)

class Slotter:
    __slots__ = list(ascii_letters)
    def __init__(self):
            for attr in ascii_letters:
                setattr(self, attr, attr)

"""import sys
print(f"Trad: {sys.getsizeof(Trad)}")
print(f"Slotter: {sys.getsizeof(Slotter)}")
t = Trad()
s = Slotter()
print(f"example of Trad: {sys.getsizeof(t)}")
print(f"example of Slotter: {sys.getsizeof(s)}")

from pympler.asizeof import asizeof
print(f"list of Slotter: {asizeof([Slotter() for i in range(1000)])=}")
print(f"list of Trad: {asizeof([Slotter() for i in range(1000)])=}")"""



def get_set_delete(obj):
  obj.x = 'val'
  obj.x
  del obj.x
  
def test_T():  
  get_set_delete(Trad())
  
def test_S():
  get_set_delete(Slotter())

""" import timeit
print(min(timeit.repeat(test_T)))
print(min(timeit.repeat(test_S)))
 """


class Descr:
    def __get__(self, obj, cls):
        return obj.__dict__[self.name]

    def __set__(self, obj, val):
        obj.__dict__[self.name] = val

    def __set_name__(self, obj, name):
        print(f"Created {name}")
        self.name = name

class C:
    d = Descr()
    e = Descr()
