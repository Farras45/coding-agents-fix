import os

ENTRY = "After every edit, run the project's test suite and linter before reporting the task done; a red or skipped test run means the task is not done, no matter how clean the diff looks."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
