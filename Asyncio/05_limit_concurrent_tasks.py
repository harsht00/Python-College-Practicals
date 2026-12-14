import asyncio

async def process_student(student_id, semaphore):
    async with semaphore:
        print(f"Processing student {student_id}...")
        await asyncio.sleep(2)
        print(f"Finished student {student_id}")

async def main():
    semaphore = asyncio.Semaphore(2)  # Allow at most 2 at a time
    tasks = [
        process_student(student_id, semaphore)
        for student_id in range(1, 6)
    ]
    await asyncio.gather(*tasks)
    print("All students processed.")

if __name__ == "__main__":
    asyncio.run(main())
