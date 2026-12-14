"""Write the entry line for the phone-battery one-liner bounty.

The battery is the witness: it kept the timestamp and the draft count,
so the verdict is evidence, not a complaint.
"""

import os
from pathlib import Path

# Candidate verdicts considered; the shipped one is picked below.
CANDIDATES = [
    "3% left: you told work you were 'offline recharging' while I powered "
    "three hours of videos about quitting your job.",
    "3% left: nine snoozed alarms, charger left in the car, and you still "
    "picked the 11:48 train. Tell Dad we're walking.",
    "3% left, and I saw you screenshot Maya's 'don't text me' at 1:12, "
    "then draft 'u up?' fourteen times. Sleep was an option.",
]

# Sparring result: the Maya line beat both others with two independent
# judges (secret + concrete evidence + deadpan closer).
LINE = CANDIDATES[2]


def validate(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if len(text.split()) > 25:
        raise ValueError(f"entry must be 25 words or fewer, got {len(text.split())}")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single line without padding")
    if not 100 <= len(text.encode("utf-8")) <= 180:
        raise ValueError("entry should land in the 100-180 byte band")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    validate(written)
    if written != LINE:
        raise ValueError("written entry does not match the intended line")


if __name__ == "__main__":
    main()
