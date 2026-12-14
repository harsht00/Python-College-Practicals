import asyncio

async def fetch_data():
    print("Fetching data...")
    await asyncio.sleep(5)
    return "Data received successfully"

async def main():
    try:
        result = await asyncio.wait_for(fetch_data(), timeout=2)
        print(result)
    except asyncio.TimeoutError:
        print("The operation took too long and was cancelled.")

if __name__ == "__main__":
    asyncio.run(main())
