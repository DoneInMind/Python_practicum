import sys

data = sys.stdin.buffer.read()
if data:
    n = data[0]
    tail = data[1:]
    l = len(tail)

    parts = []
    for i in range(n):
        st = i * l // n
        end = (i + 1) * l // n
        parts.append(tail[st:end])

    parts.sort()

    res = bytes([n]) + b''.join(parts)
    sys.stdout.buffer.write(res)
