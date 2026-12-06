"""Write today's path to 6174 (Kaprekar's routine) into README.md.

Today's date in Portland (MMDD) is the starting number, and every step is
shown in a "See the math" drop-down. A date whose four digits are all the
same (for example 1111) never reaches 6174, so it falls back to the year.
"""
import datetime as dt
import pathlib
import re
from zoneinfo import ZoneInfo

START, END = "<!-- KAPREKAR:START -->", "<!-- KAPREKAR:END -->"


def kaprekar_steps(n: int) -> list[tuple[int, str, str, int]]:
    """Return (start, largest-first, smallest-first, result) for each step."""
    steps = []
    while n != 6174:
        digits = f"{n:04d}"
        high = "".join(sorted(digits, reverse=True))
        low = "".join(sorted(digits))
        result = int(high) - int(low)
        steps.append((n, high, low, result))
        n = result
    return steps


def build_block(today: dt.date) -> str:
    seed = f"{today:%m%d}"
    label = f"Today's date ({today:%m/%d})"
    if len(set(seed)) == 1:
        seed = f"{today:%Y}"
        label = f"This year ({seed})"
    steps = kaprekar_steps(int(seed))
    count = len(steps)
    rows = []
    for start, high, low, result in steps:
        shown = f"**{result:04d}** ✓" if result == 6174 else f"{result:04d}"
        rows.append(f"| {start:04d} | {high} | {low} | {shown} |")
    return "\n".join([
        START,
        f"**{label}, run through the same steps: it reaches 6174 in "
        f"{count} step{'s' if count != 1 else ''}.**",
        "",
        "<details>",
        "<summary>See the math</summary>",
        "",
        "| Start | Largest first | − Smallest first | = Result |",
        "|---|---|---|---|",
        *rows,
        "",
        "</details>",
        END,
    ])


def main() -> None:
    today = dt.datetime.now(ZoneInfo("America/Los_Angeles")).date()
    block = build_block(today)
    readme = pathlib.Path("README.md")
    text = readme.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit("Kaprekar markers not found in README.md")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    readme.write_text(new, encoding="utf-8")
    print(block)


if __name__ == "__main__":
    main()
