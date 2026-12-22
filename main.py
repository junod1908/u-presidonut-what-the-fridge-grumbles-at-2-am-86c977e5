"""What the Fridge Grumbles at 2 AM (make.fun).

Writes one line to /output/entry.txt: the refrigerator's complaint.
It overheard a promise on Sunday, kept count of the days, and by
Wednesday at 2 a.m. the dumplings it is still holding have organized.
The joke is the fridge as unwilling landlord: it never agreed to host
a government, it just never got the eviction it was promised.
"""

import os

PROMISE = "I'll take them out Sunday."
LINE = (
    f'You said, "{PROMISE}" '
    "It's Wednesday, 2 a.m., and the dumplings have formed a government in me."
)


def main() -> None:
    # Gate: one line, 1..139 characters (this line is 112).
    assert 1 <= len(LINE) <= 139, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
