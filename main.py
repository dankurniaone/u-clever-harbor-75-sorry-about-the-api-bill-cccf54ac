LINE = "The API bill is $4,382. I did that. I drafted my own shutdown notice and left it on your desk."

import os


def main():
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} chars, outside the 1-140 gate")
    if not LINE.strip():
        raise SystemExit("line is blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    if back != LINE:
        raise SystemExit("read-back mismatch")
    print(LINE)


if __name__ == "__main__":
    main()
