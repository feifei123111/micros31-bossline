"""One line to your boss you'd never send (<=200 chars)."""

LINE = (
    "Per my last email — the one that came back to the team with your name on it — "
    "your 2 a.m. 'quick question' can wait until the promotion you gave your nephew "
    "starts answering them."
)


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
