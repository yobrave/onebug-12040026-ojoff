"""Ship the office joke entry for the pucuys laugh-off bounty.

Validates the one-line joke staged next to this file against the gate,
then drops it into the scorer's output folder as entry.txt.
"""
import json
import os
import pathlib
import sys

JOKE_MAX = 200
SLUG = "u-pucuys-one-line-office-joke-laugh-off-6a6d93c1"


def grab_joke():
    base = pathlib.Path(__file__).resolve().parent
    text = (base / "entry.txt").read_text(encoding="utf-8")
    return " ".join(text.split())


def inspect(joke):
    notes = []
    if not joke:
        notes.append("blank joke")
    if len(joke) > JOKE_MAX:
        notes.append(f"length {len(joke)} above cap {JOKE_MAX}")
    return notes


def emit(joke):
    zone = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    zone.mkdir(parents=True, exist_ok=True)
    spot = zone / "entry.txt"
    spot.write_text(joke + "\n", encoding="utf-8")
    return spot


def pipeline():
    joke = grab_joke()
    notes = inspect(joke)
    tally = {
        "slug": SLUG,
        "joke": joke,
        "size": len(joke),
        "cap": JOKE_MAX,
        "words": len(joke.split(" ")),
        "notes": notes,
        "shipped": False,
    }
    if not notes:
        tally["where"] = str(emit(joke))
        tally["shipped"] = True
    print(json.dumps(tally))
    return 1 if notes else 0


sys.exit(pipeline())
