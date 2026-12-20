"""Out-of-office auto-reply entry.

Writes one line (200 characters or fewer) to /output/entry.txt.
The gag: urgent mail gets delegated to the least qualified
colleague available, and he is already abusing his authority.
"""

import os

LINE = (
    "Out of office until Monday. Urgent emails go to my houseplant: "
    "full authority, zero training, and he has already approved "
    "everyone's leave, including mine. Twice."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
