import os

PARTS = []
PARTS.append("My badge expired")
PARTS.append(" at 9:00,")
PARTS.append(" security gave me")
PARTS.append(" a visitor sticker,")
PARTS.append(" and visitors are")
PARTS.append(" not allowed to")
PARTS.append(" submit anything.")

def entry_text():
    return "".join(PARTS)

def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

def main():
    text = entry_text()
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)

if __name__ == "__main__":
    main()
