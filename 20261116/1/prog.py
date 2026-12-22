from collections import UserString


class DivStr(UserString):
    def __init__(self, seq=""):
        super().__init__(seq)

    def __floordiv__(self, n):
        size = len(self) // n
        for i in range(n):
            yield self[i * size:(i + 1) * size]

    def __mod__(self, n):
        size = len(self) // n
        return self[n * size:]


import sys
exec(sys.stdin.read())
