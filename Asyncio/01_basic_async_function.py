import asyncio

async def greet(name):
    print(f"Hello, {name}!")
    await asyncio.sleep(2)
    print(f"Welcome, {name}!")

async def main():
    await greet("Harsh")

if __name__ == "__main__":
    asyncio.run(main())
