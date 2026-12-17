"""Write the one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I stopped at 'works on my machine' because that was the docs, "
    "the disclaimer, and the whole test suite — a second line would "
    "have required a second successful run."
)


def main() -> None:
    # Gate guard: the excuse must stay one line within the 280-char cap.
    assert "\n" not in LINE and 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
