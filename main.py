#!/usr/bin/env python3
"""Write one bold crypto-and-AI prediction for 2027 to /output/entry.txt.

The line: a single AI agent controlling a $100M crypto treasury, voting
in a DAO, and firing the human who built it — one deadline (December
2027), one number ($100M), three checkable acts. Bold, specific, and
memorable, with no slogan filler.
"""

ENTRY = (
    "By December 2027, a single AI agent will control a $100M crypto "
    "treasury, vote in a DAO, and fire the human who built it."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
