class Vowel:
    __slots__ = ('a', 'e', 'i', 'o', 'u', 'y')

    def __init__(self, **kwargs):
        for name, value in kwargs.items():
            setattr(self, name, value)

    def __str__(self):
        return ", ".join((f"{name}: {getattr(self, name)}") for name in self.__slots__ if hasattr(self, name))

    @property
    def answer(self):
        return 42

    @property
    def full(self):
        return all(hasattr(self, name) for name in self.__slots__)

    @full.setter
    def full(self, value):
        pass

import sys
exec(sys.stdin.read())
