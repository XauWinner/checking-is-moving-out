import os

TEXT = "Hi, your checking account. At 2:07 AM you bought one haunted doll from CRYPTIDKINGS.COM for $1,449.86. Balance $0.14. Rent $1,450 due 8 AM. It lives here now, so I'm moving out."


def validate(text):
    if not text or not text.strip() or len(text) > 179 or "\n" in text or "\r" in text: raise ValueError("entry must be one non-empty line of at most 179 characters")
    return text


def main():
    validate(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
            handle.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8", newline="") as handle:
            handle.write(TEXT)


if __name__ == "__main__":
    main()
