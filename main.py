"""The $75 Cancellation - one-line review entry writer."""

LINE = 'My 2026 car insurance rose $34, so I drove over to cancel it in person and got a $75 ticket for not signaling left into its lot.'

# Gate: exactly one line, 1..200 characters, no newline characters.
def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert "\r" not in LINE
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
