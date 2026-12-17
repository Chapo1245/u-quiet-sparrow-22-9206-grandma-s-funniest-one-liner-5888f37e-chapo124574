"""Write grandma's funniest one-liner to /output/entry.txt."""
import os

LINE = (
    "I keep my hearing aids in the cookie jar, dear \u2014 "
    "when your cousins visit I'm not deaf, I'm just at peace. Cookie?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
