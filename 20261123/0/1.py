


def dumper(f):
    def newfun(*args):
        print(">", args)
        res = f(*args)
        print("<", res)
        return res
    return newfun

@dumper
def fun(a, b):
    return a * 2 * b

def isint(f):
    def newfun(*args):
        for x in args:
            if not(isinstance(x, int)):
                raise TypeError
        else: return f(*args)
    return newfun

@isint
def f1(a, b):
    return a + b



def multicall(num):
    def decor(fun):
        def newfun(*args):
            return [fun(*args) for i in range(num)]
        return newfun
    return decor

@multicall(3)
def printf():
    print("Hello, world!")



def istype(t):
    def decor(f):
        def newfun(*args):
            for x in args:
                if not(isinstance(x, t)):
                    raise TypeError
            else: return f(*args)
        return newfun
    return decor

@istype(int)
def f1(a, b):
    return a + b



class istype:
    def __init__(self, t, fun):
        self.type = t
        self.fun = fun

    def __call__(self, *args):
        for x in args:
            if not(isinstance(x, self.type)):
                raise TypeError
        else: return self.fun(*args)



class Sender:
    _logic = False

    @classmethod
    def report(self):
        if not(self._logic):
            print("Greetings!")
            self._logic = True
        else: print("Get away!")

class Asker():
    @staticmethod
    def askall(lst):
        for x in lst:
            x.report()

