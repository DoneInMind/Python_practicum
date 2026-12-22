import asyncio
import heapq

BASE = 0.0
STOP = None
EVENTS = []
SEQUENCE = 0


async def wait_until(target, delay):
    global SEQUENCE
    loop = asyncio.get_running_loop()
    future = loop.create_future()
    SEQUENCE += 1
    heapq.heappush(EVENTS, (target, -delay, SEQUENCE, future))
    return await future


async def scheduler():
    loop = asyncio.get_running_loop()
    while True:
        if not EVENTS:
            await asyncio.sleep(0)
            continue

        target = EVENTS[0][0]
        now = loop.time()
        if target > now:
            await asyncio.sleep(target - now)

        while EVENTS and EVENTS[0][0] == target:
            _, _, _, future = heapq.heappop(EVENTS)
            if not future.done():
                future.set_result(None)


async def writer(queue, delay):
    number = 0
    while not STOP.is_set():
        await wait_until(BASE + (number + 1) * delay, delay)
        if STOP.is_set():
            return
        await queue.put(f"{number}_{delay}")
        number += 1


async def stacker(queue, stack):
    while not STOP.is_set():
        item = await queue.get()
        await stack.put(item)


async def reader(stack, count, delay):
    await asyncio.sleep(delay)
    for _ in range(count):
        item = await stack.get()
        print(item, flush=True)
        await asyncio.sleep(delay)
    STOP.set()


async def main():
    global BASE, STOP
    delay1, delay2, delay3, count = eval(input())
    queue = asyncio.Queue()
    stack = asyncio.Queue()
    STOP = asyncio.Event()
    BASE = asyncio.get_running_loop().time()

    tasks = [
        asyncio.create_task(scheduler()),
        asyncio.create_task(writer(queue, delay1)),
        asyncio.create_task(writer(queue, delay2)),
        asyncio.create_task(stacker(queue, stack)),
        asyncio.create_task(reader(stack, count, delay3)),
    ]
    await asyncio.wait(tasks[1:], return_when=asyncio.FIRST_COMPLETED)
    for task in tasks:
        task.cancel()
    await asyncio.gather(*tasks, return_exceptions=True)


asyncio.run(main())
