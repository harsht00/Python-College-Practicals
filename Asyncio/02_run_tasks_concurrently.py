import asyncio

async def download_file(filename, seconds):
    print(f"Starting download: {filename}")
    await asyncio.sleep(seconds)  # Simulates download waiting
    print(f"Finished download: {filename}")
    return filename

async def main():
    results = await asyncio.gather(
        download_file("notes.pdf", 3),
        download_file("photo.jpg", 2),
        download_file("report.docx", 1)
    )
    print("Downloaded files:", results)

if __name__ == "__main__":
    asyncio.run(main())
