import functools
import inspect

class dump(type):
    def __new__(mcs, name, bases, namespace):
        for key, value in namespace.items():
            if inspect.isfunction(value):
                namespace[key] = mcs._wrap(value)
        return super().__new__(mcs, name, bases, namespace)

    @staticmethod
    def _wrap(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            print(f"{func.__name__}: {args[1:]}, {kwargs}")
            return func(*args, **kwargs)
        return wrapper

import sys
exec(sys.stdin.read())
