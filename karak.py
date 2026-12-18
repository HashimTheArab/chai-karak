"""Scale the house recipe and run a blind, paired karak tasting."""

import argparse
import csv
import random
import re
import sys
from collections import Counter

FIELDS = ("taster", "first", "second", "house", "pick", "reason")


def brew(cups, half=False, saffron=False):
    """Return the starting quantities for 150 ml servings."""
    return {
        "Water (ml)": 130 * cups,
        "Assam CTC (g)": 3.5 * cups,
        "Evaporated milk (ml)": 50 * cups,
        "Sugar (g)": (6 if half else 12) * cups,
        "Green cardamom (pods)": 2 * cups,
        "Saffron (strands)": 2 * cups if saffron else 0,
        "Target yield (ml)": 150 * cups,
    }


def panel(size):
    """Make a private serving key with the house cup first for half the panel, rounded at random."""
    rng = random.SystemRandom()
    codes = rng.sample(range(100, 1000), 2 * size)
    order = [0, 1] * (size // 2)
    if size % 2:
        order.append(rng.randrange(2))
    rng.shuffle(order)
    for i, position in enumerate(order):
        pair = codes[2 * i : 2 * i + 2]
        yield (i + 1, *pair, pair[position], "", "")


def score(file):
    """Count complete ballots, keeping ties separate from either preference."""
    rows = csv.DictReader(file)
    if rows.fieldnames != list(FIELDS):
        raise ValueError("Expected header " + ",".join(FIELDS))
    seen = set()
    codes = set()
    counts = Counter()
    for row in rows:
        if None in row or None in row.values():
            raise ValueError(f"Line {rows.line_num} has the wrong number of columns")
        taster, first, second, house, pick, _ = (row[k].strip() for k in FIELDS)
        pair = {first, second}
        if not taster or taster in seen:
            raise ValueError(f"Missing or duplicate taster on line {rows.line_num}")
        if not all(re.fullmatch(r"[1-9][0-9]{2}", code) for code in pair):
            raise ValueError(f"Expected three-digit codes for taster {taster}")
        if len(pair) != 2 or codes & pair or house not in pair:
            raise ValueError(f"Invalid or reused sample codes for taster {taster}")
        if pick in pair:
            counts["house" if pick == house else "shop"] += 1
        elif pick.lower() == "tie":
            counts["tie"] += 1
        else:
            raise ValueError(f"Taster {taster} must pick {first}, {second} or tie")
        seen.add(taster)
        codes.update(pair)
    if not seen:
        raise ValueError(
            "No ballots. The literature review has progressed further than breakfast."
        )
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    recipe = commands.add_parser("brew", help="scale the recipe")
    recipe.add_argument("cups", type=int)
    recipe.add_argument("--half-sugar", action="store_true")
    recipe.add_argument("--saffron", action="store_true")
    tasting = commands.add_parser("panel", help="print a private serving key as CSV")
    tasting.add_argument("tasters", type=int)
    results = commands.add_parser("score", help="count preferences after the tasting")
    results.add_argument("sheet")

    args = parser.parse_args()
    if args.command == "brew":
        if args.cups < 1:
            parser.error("Brew at least one cup")
        for name, value in brew(args.cups, args.half_sugar, args.saffron).items():
            print(f"{name:<24} {value:g}")
        if args.cups != 2:
            print(
                "Keep the brew times fixed. Check the strained volume before topping up."
            )
    elif args.command == "panel":
        if not 1 <= args.tasters <= 450:
            parser.error("Three-digit codes allow 1 to 450 tasters per sheet")
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(panel(args.tasters))
    else:
        try:
            with open(args.sheet, encoding="utf-8-sig", newline="") as file:
                counts = score(file)
        except (ValueError, OSError, csv.Error) as exc:
            parser.error(str(exc))
        print(
            f"House {counts['house']}  |  Shop {counts['shop']}  |  Tie {counts['tie']}"
        )
        print(f"Total ballots {sum(counts.values())}")


if __name__ == "__main__":
    main()
