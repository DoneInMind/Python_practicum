import sys
from math import *


def run():
    functions = {}
    defined = 1
    processed = 0

    for raw in sys.stdin:
        line = raw.strip()
        processed += 1
        if not line:
            continue

        if line.startswith(":"):
            parts = line[1:].split()
            name = parts[0]
            functions[name] = (parts[1:-1], parts[-1])
            defined += 1
            continue

        parts = line.split(maxsplit=1)
        name = parts[0]
        rest = parts[1] if len(parts) > 1 else ""

        if name == "quit":
            fmt = eval(rest, globals())
            print(fmt.format(defined, processed))
            break

        if name not in functions:
            continue

        params, expression = functions[name]
        if len(params) == 0:
            args = []
        elif len(params) == 1:
            args = [eval(rest, globals())]
        else:
            args = [eval(token, globals()) for token in rest.split()]

        local_vars = dict(zip(params, args))
        print(eval(expression, globals(), local_vars))


run()
