import asyncio

async def prepare_order(order_id):
    print(f"Preparing order {order_id}...")
    await asyncio.sleep(2)
    print(f"Order {order_id} is ready.")
    return f"Order-{order_id}"

async def main():
    task1 = asyncio.create_task(prepare_order(101))
    task2 = asyncio.create_task(prepare_order(102))
    print("Both orders have been scheduled.")

    result1 = await task1
    result2 = await task2
    print("Completed:", result1, result2)

if __name__ == "__main__":
    asyncio.run(main())
