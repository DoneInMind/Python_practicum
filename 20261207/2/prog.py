import sys
import math


def main():
    labels = {}
    commands = []
    jumps = {"ifeq", "ifne", "ifgt", "ifge", "iflt", "ifle"}

    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue

        parts = line.split()
        if parts and parts[0].endswith(":"):
            labels[parts[0][:-1]] = len(commands)
            rest = line[len(parts[0]):].lstrip()
            parts = rest.split() if rest else []

        if not parts:
            continue

        op = parts[0]
        args = parts[1:]
        if op == "stop" and len(args) == 0:
            commands.append(("stop",))
        elif op == "store" and len(args) == 2:
            commands.append(("store", args[0], args[1]))
        elif op in {"add", "sub", "mul", "div"} and len(args) == 3:
            commands.append((op, args[0], args[1], args[2]))
        elif op in jumps and len(args) == 3:
            commands.append((op, args[0], args[1], args[2]))
        elif op == "out" and len(args) == 1:
            commands.append(("out", args[0]))

    for command in commands:
        if command[0] in jumps and command[3] not in labels:
            return

    values = {}
    pc = 0
    while pc < len(commands):
        command = commands[pc]
        op = command[0]

        if op == "stop":
            break
        if op == "store":
            try:
                value = float(command[1])
            except ValueError:
                value = 0.0
            values[command[2]] = value
            pc += 1
        elif op in {"add", "sub", "mul", "div"}:
            left = values.get(command[1], 0.0)
            right = values.get(command[2], 0.0)
            try:
                if op == "add":
                    result = left + right
                elif op == "sub":
                    result = left - right
                elif op == "mul":
                    result = left * right
                else:
                    result = left / right
            except Exception:
                result = math.inf
            values[command[3]] = result
            pc += 1
        elif op in jumps:
            left = values.get(command[1], 0.0)
            right = values.get(command[2], 0.0)
            if op == "ifeq":
                condition = left == right
            elif op == "ifne":
                condition = left != right
            elif op == "ifgt":
                condition = left > right
            elif op == "ifge":
                condition = left >= right
            elif op == "iflt":
                condition = left < right
            else:
                condition = left <= right
            pc = labels[command[3]] if condition else pc + 1
        elif op == "out":
            print(values.get(command[1], 0.0))
            pc += 1
        else:
            pc += 1


main()
