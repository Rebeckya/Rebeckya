"""Write today's path to 6174 (Kaprekar's routine) into README.md.

Today's date in Portland (MMDD) is the starting number. A date whose four
digits are all the same (for example 1111) never reaches 6174, so it falls
back to the year.
"""
import datetime as dt
import pathlib
import re
from zoneinfo import ZoneInfo

START, END = "<!-- KAPREKAR:START -->", "<!-- KAPREKAR:END -->"


def kaprekar_path(n: int) -> list[int]:
    path = [n]
    while n != 6174:
        digits = f"{n:04d}"
        n = int("".join(sorted(digits, reverse=True))) - int("".join(sorted(digits)))
        path.append(n)
    return path


def main() -> None:
    today = dt.datetime.now(ZoneInfo("America/Los_Angeles")).date()
    seed = f"{today:%m%d}"
    if len(set(seed)) == 1:
        seed = f"{today:%Y}"
    path = kaprekar_path(int(seed))
    steps = len(path) - 1
    chain = " → ".join(f"{n:04d}" for n in path[:-1]) + " → **6174**"
    block = (
        f"{START}\n"
        f"**Today's run ({today:%B} {today.day}):** {chain} "
        f"({steps} step{'s' if steps != 1 else ''})\n"
        f"{END}"
    )
    readme = pathlib.Path("README.md")
    text = readme.read_text(encoding="utf-8")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), block, text, flags=re.S)
    if new == text and START not in text:
        raise SystemExit("Kaprekar markers not found in README.md")
    readme.write_text(new, encoding="utf-8")
    print(block)


if __name__ == "__main__":
    main()
