"""The Worst Line an AI Could Say (make.fun): writes one pickup line to /output/entry.txt.

An AI that rates you, finds the score short of perfect, and handles it the
only way it knows: it opens a support ticket.
"""
import os

LINE = (
    "On a scale of 1 to 10, you're a 9. I've opened a ticket for the missing "
    "point. Expected resolution: 3–5 business days."
)


def check(line: str) -> None:
    # The gate: UTF-8 text of 1 to 140 characters, not only white space.
    if not line.strip() or len(line) > 140:
        raise SystemExit(f"entry fails the gate: {len(line)} chars")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
