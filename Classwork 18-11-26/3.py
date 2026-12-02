import asyncio

async def fn():
    print('This is')
    await asyncio.sleep(1)
    print("Asyncio program")
    await asyncio.sleep(2)
    print("Not multithreading")

await fn()