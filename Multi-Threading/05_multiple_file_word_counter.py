# Real-life example 5: Count words in multiple text files at the same time.
# Create a folder named "text_files" beside this Python file and add .txt files.

from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

folder = Path(__file__).parent / "text_files"

def count_words(file_path):
    try:
        text = file_path.read_text(encoding="utf-8")
        count = len(text.split())
        return file_path.name, count
    except OSError as error:
        return file_path.name, f"Could not read file: {error}"

def main():
    if not folder.exists():
        folder.mkdir()
        print(f"Created folder: {folder}")
        print("Add some .txt files to this folder and run the program again.")
        return

    files = list(folder.glob("*.txt"))

    if not files:
        print("No .txt files found in the text_files folder.")
        return

    with ThreadPoolExecutor(max_workers=4) as executor:
        for filename, result in executor.map(count_words, files):
            print(f"{filename}: {result} word(s)")

    print("Word counting completed.")

if __name__ == "__main__":
    main()
