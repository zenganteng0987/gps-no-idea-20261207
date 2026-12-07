"""Write the single GPS entry line to /output/entry.txt."""

import os

# The exact final line for this entry (141 characters).
LINE = "In 300 meters, keep left past the petrol station we've passed three times, then take the first exit I haven't confidently recommended before."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
