import asyncio


async def merge(A1, A2, start, middle, finish, event_in1, event_in2, event_out):
    await event_in1.wait()
    await event_in2.wait()

    i, j, k = start, middle, start
    while i < middle and j < finish:
        if A1[i] <= A1[j]:
            A2[k] = A1[i]
            i += 1
        else:
            A2[k] = A1[j]
            j += 1
        k += 1

    while i < middle:
        A2[k] = A1[i]
        i += 1
        k += 1

    while j < finish:
        A2[k] = A1[j]
        j += 1
        k += 1

    event_out.set()


async def mtasks(A):
    n = len(A)
    a = list(A)
    b = [None] * n
    ready = asyncio.Event()
    ready.set()

    segments = [(i, i + 1, ready) for i in range(n)]
    tasks = []
    source, destination = a, b

    while len(segments) > 1:
        new_segments = []
        for index in range(0, len(segments), 2):
            left = segments[index]
            if index + 1 < len(segments):
                right = segments[index + 1]
            else:
                right = (left[1], left[1], ready)

            start, middle, finish = left[0], left[1], right[1]
            out_event = asyncio.Event()
            tasks.append(
                asyncio.create_task(
                    merge(
                        source,
                        destination,
                        start,
                        middle,
                        finish,
                        left[2],
                        right[2],
                        out_event,
                    )
                )
            )
            new_segments.append((start, finish, out_event))

        segments = new_segments
        source, destination = destination, source

    return tasks, source


import sys
exec(sys.stdin.read())
