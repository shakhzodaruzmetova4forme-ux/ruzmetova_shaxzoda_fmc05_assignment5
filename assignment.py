import json
from math import ceil


def parse_line(line):
    parts = line.rstrip("\n").split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")

    bread = parts[0].strip().lower()
    loaves_text = parts[1].strip()
    if not loaves_text.isdigit():
        raise ValueError("loaves must be a whole number")

    loaves = int(loaves_text)
    if loaves < 1 or loaves > 200:
        raise ValueError("loaves must be from 1 to 200")

    row_entry = (bread, loaves)
    return row_entry


def trays_needed(loaves):
    return ceil(loaves / 12)


def load_totals(filename):
    try:
        with open(filename) as file:
            totals_map = json.load(file)
    except FileNotFoundError:
        return {}
    return totals_map


assert parse_line("baguette,48\n") == ("baguette", 48)
assert parse_line(" Bun , 60 ") == ("bun", 60)
assert trays_needed(30) == 3
assert trays_needed(24) == 2
assert trays_needed(1) == 1
assert load_totals("no_such_file.json") == {}

totals = load_totals("totals.json")

lines = []
found = True
try:
    with open("today.csv") as file:
        file.readline()
        for line in file:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_loaves = 0
    errors = []

    for number, line in enumerate(lines, start=2):
        if line.strip() == "":
            continue
        try:
            bread, loaves = parse_line(line)
        except ValueError as error:
            rejected += 1
            errors.append(f"line {number}: {error}")
        else:
            totals[bread] = totals.get(bread, 0) + loaves
            today_loaves += loaves
            accepted += 1

    with open("errors.txt", "w") as file:
        for message in errors:
            file.write(message + "\n")

    with open("totals.json", "w") as file:
        json.dump(totals, file, indent=2)

    with open("history.txt", "a") as file:
        file.write(f"{accepted} accepted, {rejected} rejected, {today_loaves} loaves\n")

    print(f"Accepted orders: {accepted}")
    print(f"Rejected orders: {rejected}")
    print(f"Loaves today: {today_loaves}")
    print(f"Trays needed: {trays_needed(today_loaves)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        top_bread = None
        top_loaves = 0
        for bread, loaves in totals.items():
            print(f"  {bread}: {loaves}")
            if top_bread is None or loaves > top_loaves:
                top_bread = bread
                top_loaves = loaves
        print(f"Top bread: {top_bread} ({top_loaves} loaves)")
